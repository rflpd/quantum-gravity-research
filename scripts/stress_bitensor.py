#!/usr/bin/env python3
"""Full separated scalar stress tensor, endpoint Ward and mode-projection checks."""

from datetime import datetime, timezone
import fcntl
import itertools
import json
import multiprocessing as processes
import os
from pathlib import Path
import shutil
import signal
import time

import mpmath as mp
import numpy as np

from geometry_bridge_benchmark import ROOT, check_budget, digest
import plane_wave_vertex as modes
from retarded_response_calibration import tensor_density
from scalar_loop_normalization import serial
import separated_stress_response as scalar

CONFIG = ROOT/'config/discovery_stress_bitensor_v1.json'
CONTRACT = ROOT/'docs/stress_bitensor_contract_20260918.md'
CONFIG_HASH = '61fcb2d5a1b9e149f817c6c1cf32a12674d488572e6d1adef0228155bb965cd6'
CONTRACT_HASH = '6b0f7544834062e79c6509e5105274cbaea716874caff2338a1a39b4bfb044af'
OUTPUT = ROOT/'data/derived/stress-bitensor-v1'
INDICES = tuple(itertools.product(range(4), repeat=4))


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen stress bitensor inputs changed')
    config = json.loads(CONFIG.read_text())
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {path}')
    scalar.load_sources()
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def coordinates(value):
    if len(value) != 4:
        raise ValueError('Expected four coordinates')
    return tuple(map(scalar.finite, value))


def maxabs(array):
    return max(abs(value) for value in np.asarray(array, dtype=object).flat)


def geometry(h, point):
    h = scalar.finite(h)
    _, _, x, y = coordinates(point)
    if h < 0:
        raise ValueError('Require nonnegative tidal magnitude')
    potential = h*(x*x-y*y)
    g = np.array([[-potential, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], dtype=object)
    inv = np.array([[0, 1, 0, 0], [1, potential, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], dtype=object)
    gamma = np.zeros((4, 4, 4), dtype=object)
    for i, H, pos in ((2, h, x), (3, -h, y)):
        gamma[i, 0, 0] = H*pos
        gamma[1, 0, i] = gamma[1, i, 0] = -H*pos
    return g, inv, gamma


def field_jet(h, mass, observer, source):
    """Analytic W, both gradients and all mixed Hessian entries."""
    o, s = coordinates(observer), coordinates(source)
    U, V = o[0]-s[0], o[1]-s[1]
    z, b = scalar.world(h, o, s)
    f, fp, fpp = scalar.scalar_jet(z, mass, U > 0)
    d, D, dp, Dp = (b[key] for key in ('d', 'D', 'dp', 'Dp'))
    L = sum(dp[i]/d[i] for i in range(2))/2
    lp = [-1/U**2+1/b['a'][i]**2 for i in range(2)]
    dpp = [d[i]*((dp[i]/d[i])**2+lp[i]) for i in range(2)]
    Dpp = [-2/b['a'][i]**2+2*U*b['b'][i]/b['a'][i]**3 for i in range(2)]
    Rpp = b['R']*(L*L+sum(lp)/2)
    X, Y = o[2:], s[2:]
    zu = 2*V+sum(Dp[i]*(X[i]**2+Y[i]**2)-2*dp[i]*X[i]*Y[i] for i in range(2))
    za = np.array([zu, 2*U, *[2*D[i]*X[i]-2*d[i]*Y[i] for i in range(2)]], dtype=object)
    zb = np.array([-zu, -2*U, *[2*D[i]*Y[i]-2*d[i]*X[i] for i in range(2)]], dtype=object)
    zab = np.zeros((4, 4), dtype=object)
    zab[0, 0] = -sum(Dpp[i]*(X[i]**2+Y[i]**2)-2*dpp[i]*X[i]*Y[i] for i in range(2))
    zab[0, 1] = zab[1, 0] = -2
    for i in range(2):
        zab[0, i+2] = 2*Dp[i]*Y[i]-2*dp[i]*X[i]
        zab[i+2, 0] = -2*Dp[i]*X[i]+2*dp[i]*Y[i]
        zab[i+2, i+2] = -2*d[i]
    ra, rb = np.array([b['Rp'], 0, 0, 0], dtype=object), np.array([-b['Rp'], 0, 0, 0], dtype=object)
    rab = np.zeros((4, 4), dtype=object)
    rab[0, 0] = -Rpp
    Q = rab*f+(np.outer(ra, zb)+np.outer(za, rb))*fp+b['R']*(fpp*np.outer(za, zb)+fp*zab)
    return {'z': z, 'W': b['R']*f, 'A': ra*f+b['R']*fp*za,
            'B': rb*f+b['R']*fp*zb, 'Q': Q}


def wick_tensor(jet, mass, g, inv, gp, invp, omit_mass=False):
    W, A, B, Q = (jet[key] for key in ('W', 'A', 'B', 'Q'))
    m2 = mp.mpf(0) if omit_mass else scalar.mass_value(mass)**2
    observer_trace = Q.T @ inv @ Q
    source_trace = Q @ invp @ Q.T
    double_trace = sum(invp[c, d]*observer_trace[c, d] for c in range(4) for d in range(4))
    double_trace += m2*(A @ inv @ A+B @ invp @ B)+m2*m2*W*W
    observer_trace += m2*np.outer(B, B)
    source_trace += m2*np.outer(A, A)
    N = np.empty((4, 4, 4, 4), dtype=object)
    for a, b, c, d in INDICES:
        N[a, b, c, d] = (Q[a, c]*Q[b, d]+Q[a, d]*Q[b, c]
            -g[a, b]*observer_trace[c, d]-gp[c, d]*source_trace[a, b]
            +g[a, b]*gp[c, d]*double_trace/2)
    return N


def tensors(h, mass, observer, source):
    jet = field_jet(h, mass, observer, source)
    g, inv, _ = geometry(h, observer)
    gp, invp, _ = geometry(h, source)
    return np.array([wick_tensor(jet, mass, g, inv, gp, invp),
                     wick_tensor(jet, mass, g, inv, gp, invp, omit_mass=True)], dtype=object)


def retarded_tensor(N, z, U):
    if z == 0 or U == 0:
        raise ValueError('Excluded light-cone or coincident distribution')
    if U < 0 or z > 0:
        return np.zeros(N.shape, dtype=object)
    return np.array([-2*mp.im(v) for v in N.flat], dtype=object).reshape(N.shape)


def derivative_tensors(h, mass, observer, source, endpoint, step):
    if endpoint not in (0, 1) or step <= 0:
        raise ValueError('Expected endpoint0/1 and positive step')
    derivative = []
    for coordinate in range(4):
        total = np.zeros((2, 4, 4, 4, 4), dtype=object)
        for displacement, weight in ((-2, 1), (-1, -8), (1, 8), (2, -1)):
            points = [list(observer), list(source)]
            points[endpoint][coordinate] += displacement*step
            total += weight*tensors(h, mass, *points)
        derivative.append(total/(12*step))
    return np.array(derivative, dtype=object)


def divergence(N, derivatives, inv, gamma, endpoint, omit_connection=False):
    if endpoint == 1:
        N = N.transpose(2, 3, 0, 1)
        derivatives = derivatives.transpose(0, 3, 4, 1, 2)
    answer = np.zeros((4, 4, 4), dtype=object)
    inverse_entries = [(a, e, inv[a, e]) for a in range(4) for e in range(4) if inv[a, e] != 0]
    for b, c, d in itertools.product(range(4), repeat=3):
        value = mp.mpc(0)
        for a, e, coefficient in inverse_entries:
            term = derivatives[e, a, b, c, d]
            if not omit_connection:
                term -= sum(gamma[f, e, a]*N[f, b, c, d]+gamma[f, e, b]*N[a, f, c, d]
                            for f in range(4))
            value += coefficient*term
        answer[b, c, d] = value
    return answer


def graviton_mode(h, point, omega, polarization, longitudinal=True):
    h, omega = scalar.finite(h), scalar.finite(omega)
    u, v, x, y = coordinates(point)
    if h < 0 or omega <= 0 or polarization not in scalar.POLARIZATIONS:
        raise ValueError('Invalid mode parameter')
    modes.pre_caustic([h, -h], u)
    P = scalar.POLARIZATIONS[polarization]
    e = [modes.jacobi(H, u)[1] for H in (h, -h)]
    f = [-H*modes.jacobi(H, u)[0]/E for H, E in zip((h, -h), e)]
    A = 1/mp.sqrt(e[0]*e[1])
    pos = (x, y)
    V = v+sum(f[i]*pos[i]**2 for i in range(2))/2
    phase = mp.exp(1j*omega*V)
    tensor = np.zeros((4, 4), dtype=object)
    for i, j in itertools.product(range(2), repeat=2):
        tensor[i+2, j+2] = A*P[i][j]
    for i in range(2):
        tensor[1, i+2] = tensor[i+2, 1] = -A*sum(f[j]*pos[j]*P[j][i] for j in range(2))
    tensor[1, 1] = A*sum(f[i]*pos[i]*P[i][j]*f[j]*pos[j] for i, j in itertools.product(range(2), repeat=2))
    if longitudinal:
        tensor[1, 1] -= 1j*A/omega*sum(P[i][i]*f[i] for i in range(2))
    return tensor*phase


def mode_checks(h, point, omega, polarization):
    u, v, x, y = point
    P = scalar.POLARIZATIONS[polarization]
    hs = [h, -h]
    e = [modes.jacobi(H, u)[1] for H in hs]
    f = [-H*modes.jacobi(H, u)[0]/E for H, E in zip(hs, e)]
    pos = (x, y)
    J = mp.eye(4)
    J[1, 0] = -sum((f[i]**2-hs[i])*pos[i]**2 for i in range(2))/2
    for i in range(2):
        J[1, i+2] = -f[i]*e[i]*pos[i]
        J[i+2, 0] = f[i]*pos[i]
        J[i+2, i+2] = e[i]
    V = v+sum(f[i]*pos[i]**2 for i in range(2))/2
    transformed = J*modes.mode(hs, u, omega, P)*J.T*mp.exp(1j*omega*V)
    full = graviton_mode(h, point, omega, polarization)
    g, _, gamma = geometry(h, point)
    g_rosen = mp.matrix([[sum(J[a, i]*g[a, b]*J[b, j] for a in range(4) for b in range(4))
                          for j in range(4)] for i in range(4)])
    expected_metric = mp.matrix([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, e[0]**2, 0], [0, 0, 0, e[1]**2]])
    lorenz = []
    for longitudinal in (True, False):
        H = graviton_mode(h, point, omega, polarization, longitudinal)
        residual = []
        for b in range(4):
            value = 0
            for a in range(4):
                def component(q):
                    p = list(point)
                    p[a] = q
                    return graviton_mode(h, p, omega, polarization, longitudinal)[a, b]
                value += mp.diff(component, point[a])
                value += sum(gamma[a, a, c]*H[c, b]+gamma[b, a, c]*H[a, c] for c in range(4))
            residual.append(value)
        lorenz.append(max(map(abs, residual)))
    return {'jacobian_metric_residual': max(abs(g_rosen[i, j]-expected_metric[i, j]) for i in range(4) for j in range(4)),
            'mode_transform_residual': max(abs(full[i, j]-transformed[i, j]) for i in range(4) for j in range(4)),
            'trace_residual': abs(sum(g[a, b]*full[a, b] for a in range(4) for b in range(4))),
            'lorenz_residual': lorenz[0], 'no_longitudinal_lorenz_residual': lorenz[1]}


def project(N, observer_mode, source_mode):
    return sum(mp.conj(observer_mode[a, b])*N[a, b, c, d]*source_mode[c, d] for a, b, c, d in INDICES)


def run_setting(task):
    setting, c = task
    started = time.monotonic()
    with mp.workdps(c['dps']):
        h, mass = scalar.finite(setting['h']), scalar.mass_value(setting['mass'])
        observer = list(coordinates(c['observer']))
        if 'observer_v' in setting:
            observer[1] = scalar.finite(setting['observer_v'])
        observer, source = tuple(observer), coordinates(c['source'])
        z, _ = scalar.world(h, observer, source)
        if (z < 0) != (setting['separation'] == 'timelike'):
            raise ValueError('Frozen separation classification is incorrect')
        pair = tensors(h, mass, observer, source)
        N = pair[0]
        exchange = tensors(h, mass, source, observer)[0].transpose(2, 3, 0, 1)
        conjugate = np.array([mp.conj(v) for v in N.flat], dtype=object).reshape(N.shape)
        symmetric_error = max(maxabs(N-N.transpose(1, 0, 2, 3)), maxabs(N-N.transpose(0, 1, 3, 2)))
        jet = field_jet(h, mass, observer, source)
        jet_errors = []
        for a, b in c['jet_entries']:
            def component(q, r):
                o, s = list(observer), list(source)
                o[a], s[b] = q, r
                return scalar.wightman(h, mass, o, s)
            direct = mp.diff(component, (observer[a], source[b]), (1, 1))
            jet_errors.append(scalar.scaled_error(direct, jet['Q'][a, b]))
        ward = []
        for step in map(scalar.finite, c['ward_steps']):
            for endpoint, point in enumerate((observer, source)):
                _, inv, gamma = geometry(h, point)
                derivatives = derivative_tensors(h, mass, observer, source, endpoint, step)
                correct = divergence(pair[0], derivatives[:, 0], inv, gamma, endpoint)
                mass_wrong = divergence(pair[1], derivatives[:, 1], inv, gamma, endpoint)
                no_connection = divergence(pair[0], derivatives[:, 0], inv, gamma, endpoint, omit_connection=True)
                scale = max(mp.mpf(1), maxabs(pair[0]), maxabs(derivatives[:, 0]))
                ward.append({'step': step, 'endpoint': endpoint,
                             'max_absolute_residual': maxabs(correct), 'scale': scale,
                             'max_scaled_residual': maxabs(correct)/scale,
                             'omitted_mass_max_residual': maxabs(mass_wrong),
                             'omitted_connection_max_residual': maxabs(no_connection)})
        omega = scalar.finite(c['omega'])
        C = retarded_tensor(N, z, observer[0]-source[0])
        raw_commutator_max = max(abs(-2*mp.im(value)) for value in N.flat)
        # Form the real-index commutator first; complex carrier phases come later.
        projections, checked_modes = {}, {}
        for pol in scalar.POLARIZATIONS:
            H, Hp = [graviton_mode(h, p, omega, pol) for p in (observer, source)]
            wrong_H, wrong_Hp = [graviton_mode(h, p, omega, pol, False) for p in (observer, source)]
            value = project(C, H, Hp)
            wrong_order = -2*mp.im(project(N, H, Hp))
            projections[pol] = {'retarded': value, 'wrong_imaginary_part_order': wrong_order,
                                'wrong_order_difference': abs(value-wrong_order),
                                'omitted_longitudinal_projection_difference': abs(value-project(C, wrong_H, wrong_Hp))}
            checked_modes[pol] = [mode_checks(h, point, omega, pol) for point in (observer, source)]
        zero_tail_expected = z > 0 or mass == 0
        zero_tail = maxabs(C) if zero_tail_expected else None
        jet_tolerance, ward_tolerance = map(scalar.finite, (c['jet_scaled_tolerance'], c['ward_scaled_tolerance']))
        mode_residual = max(row[key] for rows in checked_modes.values() for row in rows
                            for key in ('jacobian_metric_residual', 'mode_transform_residual', 'trace_residual', 'lorenz_residual'))
        passed = (max(jet_errors) < jet_tolerance and symmetric_error < jet_tolerance
                  and maxabs(exchange-conjugate) < jet_tolerance and mode_residual < jet_tolerance
                  and all(row['max_scaled_residual'] < ward_tolerance for row in ward)
                  and (not zero_tail_expected or (zero_tail == 0 and raw_commutator_max == 0)))
        return {'setting': setting, 'observer': observer, 'source': source, 'z': z,
                'tensor_components': 256, 'pair_symmetry_residual': symmetric_error,
                'exchange_conjugacy_residual': maxabs(exchange-conjugate), 'mixed_jet_errors': jet_errors,
                'ward_rows': ward, 'mode_checks': checked_modes, 'projections': projections,
                'unrestricted_commutator_max': raw_commutator_max,
                'expected_zero_timelike_or_spacelike_retarded_max': zero_tail,
                'checks_pass': bool(passed), 'worker_pid': os.getpid(), 'elapsed_seconds': time.monotonic()-started}


def source_shear_reduction():
    observer = (mp.mpf('3/4'), mp.mpf('-2/3'), mp.mpf('1/5'), mp.mpf('-1/7'))
    N = tensors(1, 1, observer, (0, 0, 0, 0))[0]
    errors = {}
    for name, P in scalar.POLARIZATIONS.items():
        old = scalar.stress_source_projection(1, 1, observer, name)
        errors[name] = max(abs(sum(P[c][d]*N[a, b, c+2, d+2]/2 for c in range(2) for d in range(2))-old[a][b])
                           for a in range(4) for b in range(4))
    return errors


def spectral_row(s, mass, rules):
    s, mass = scalar.finite(s), scalar.mass_value(mass)
    if s <= 0:
        raise ValueError('Require positive invariant s')
    beta = mp.sqrt(1-4*mass**2/s) if s > 4*mass**2 else mp.mpf(0)
    p2 = s/4-mass**2 if beta else mp.mpf(0)
    reference = tensor_density(s, mass) if mass else s*s/(960*mp.pi**2)
    rows = []
    for n_mu, n_phi in rules:
        mu, weights = np.polynomial.legendre.leggauss(n_mu)
        phi = 2*np.pi*np.arange(n_phi)/n_phi
        transverse = np.sqrt(1-mu[:, None]**2)
        px, py = np.sqrt(float(p2))*transverse*np.cos(phi), np.sqrt(float(p2))*transverse*np.sin(phi)
        for pol in scalar.POLARIZATIONS:
            # O_P=P:T/2 has pair-rest-frame matrix element P_ij p_i p_j.
            vertex = 2*px*py if pol == 'cross' else px*px-py*py
            angular_mean = float(np.sum(weights[:, None]*vertex**2)/(2*n_phi))
            W_O = beta/(8*mp.pi)*mp.mpf('.5')*angular_mean
            im_C_O = W_O/2
            im_C_T = 4*im_C_O/2  # Divide full P:T contraction by P:P=2.
            rho = im_C_T/mp.pi
            rows.append({'rule': [n_mu, n_phi], 'polarization': pol,
                         'angular_mean_squared_matrix_element': angular_mean,
                         'angular_exact': 4*p2*p2/15, 'positive_frequency_W_O': W_O,
                         'Im_C_O': im_C_O, 'Im_C_T': im_C_T, 'rho_T': rho,
                         'scaled_reference_error': scalar.scaled_error(rho, reference)})
    return {'s': s, 'mass': mass, 'beta': beta, 'reference_rho_T': reference, 'rules': rows,
            'maximum_scaled_error': max(row['scaled_reference_error'] for row in rows)}


def calculate(config):
    c = config['calculation']
    workers = min(config['resources']['workers'], len(c['settings']), os.cpu_count() or 1)
    for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[variable] = '1'
    with processes.get_context('spawn').Pool(workers) as pool:
        rows = pool.map(run_setting, [(row, c) for row in c['settings']])
    with mp.workdps(c['dps']):
        spectra = [spectral_row(s, 1, c['sphere_rules']) for s in c['spectral_s_mass1']]
        spectra.append(spectral_row(c['spectral_massless_s'], 0, c['sphere_rules']))
        reduction = source_shear_reduction()
        floor = scalar.finite(c['negative_control_floor'])
        negatives = {
            'omitted_mass_detected': any(w['omitted_mass_max_residual'] > floor for r in rows for w in r['ward_rows']),
            'omitted_connection_detected': any(w['omitted_connection_max_residual'] > floor for r in rows for w in r['ward_rows']),
            'omitted_longitudinal_detected': any(m['no_longitudinal_lorenz_residual'] > floor for r in rows for group in r['mode_checks'].values() for m in group),
            'wrong_order_false_tail_detected': any(r['expected_zero_timelike_or_spacelike_retarded_max'] == 0
                and any(abs(p['wrong_imaginary_part_order']) > floor for p in r['projections'].values()) for r in rows)}
        scientific_rows = [{key: value for key, value in row.items() if key not in ('worker_pid', 'elapsed_seconds')} for row in rows]
        return {'geometry_rows': scientific_rows, 'spectral_rows': spectra, 'source_shear_reduction_residuals': reduction,
                'negative_controls': negatives, 'workers_used': workers,
                'all_checks_pass': (all(row['checks_pass'] for row in rows) and all(negatives.values())
                    and max(reduction.values()) < scalar.finite(c['jet_scaled_tolerance'])
                    and all(row['maximum_scaled_error'] < scalar.finite(c['double_scaled_tolerance']) for row in spectra)),
                'full_contact_terms': None, 'full_metric_convolution': None,
                'black_hole_QNM_shift': None, 'novelty_claim': False}, [
                    {'setting': r['setting'], 'pid': r['worker_pid'], 'elapsed_seconds': r['elapsed_seconds']} for r in rows]


def deadline(signum, frame):
    raise TimeoutError('Frozen bitensor wall-time limit exceeded')


def main():
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report = {'created_utc': created.isoformat(), 'config_sha256': CONFIG_HASH,
                  'contract_sha256': CONTRACT_HASH, 'script_sha256': digest(Path(__file__).read_bytes()),
                  'dependencies': config['dependencies'], 'new_acquisition_bytes': 0}
        previous = signal.signal(signal.SIGALRM, deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'], report['worker_timings'] = calculate(config)
            report['status'] = 'SEPARATED_BITENSOR_PASSED_NOT_DISCOVERY' if report['result']['all_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(serial(report), indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Frozen ledger size limit exceeded')
        path = OUTPUT/f'bitensor_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
                          'error': report.get('error')}, indent=2))
        if report['status'] != 'SEPARATED_BITENSOR_PASSED_NOT_DISCOVERY':
            raise SystemExit(1)


if __name__ == '__main__':
    main()
