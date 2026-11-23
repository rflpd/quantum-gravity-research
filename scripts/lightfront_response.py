#!/usr/bin/env python3
"""Absolute pre-caustic light-front stress response and finite delayed probe."""

from datetime import datetime, timezone
import fcntl
from fractions import Fraction as F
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
import plane_wave_vertex as vertex
import quartic_phase_matching as action
from retarded_response_calibration import finite_complex, fhat_closed, tensor_density
from scalar_loop_normalization import serial
import separated_stress_response as scalar

CONFIG = ROOT/'config/discovery_lightfront_response_v1.json'
CONTRACT = ROOT/'docs/lightfront_response_contract_20260918.md'
CONFIG_HASH = '2df78704a147b15d1ab1ac3a7c510302e7d669e1087f553fe6b4965e9d40a044'
CONTRACT_HASH = '0fdef122c1ce97470643fafb1ea61492053c2e37276e5e41340de834ade57b7d'
OUTPUT = ROOT/'data/derived/lightfront-response-v1'
POLS = scalar.POLARIZATIONS


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen light-front input changed')
    config = json.loads(CONFIG.read_text())
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {path}')
    scalar.load_sources()
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def background(h, U, omega):
    h, U, omega = map(scalar.finite, (h, U, omega))
    if h < 0 or U <= 0 or omega <= 0:
        raise ValueError('Require h>=0, U>0 and omega>0')
    vertex.pre_caustic([h, -h], U)
    g = scalar.geometry(h, U)
    a, b = g['a'], g['b']
    return {**g, 'h': h, 'U': U, 'omega': omega,
            'r': tuple(bi/ai for ai, bi in zip(a, b)),
            'f': tuple(H*ai/bi for H, ai, bi in zip((h, -h), a, b)),
            'M': tuple(1/(ai*bi) for ai, bi in zip(a, b))}


def curvature_matrix(g, P, Q):
    d, b = g['d'], g['b']
    K = sum(P[i][i]*b[i]*d[i] for i in range(2))*sum(Q[i][i]*b[i]*d[i] for i in range(2))
    K += 2*sum(P[i][j]*Q[i][j]*d[i]*d[j] for i in range(2) for j in range(2))
    return K*g['R']


def monomial(i, j=None):
    return tuple(int(k == i)+(0 if j is None else int(k == j)) for k in range(2))


def brinkmann_polynomial(g, xi, P, Q, longitudinal=True):
    xi = scalar.finite(xi)
    if not 0 < xi < 1:
        raise ValueError('Require 0<xi<1')
    a, r, f, omega = g['a'], g['r'], g['f'], g['omega']
    momenta = [omega*xi, omega*(1-xi)]
    mixed = []
    for p in momenta:
        rows = []
        for i in range(2):
            row = [{monomial(i): -p*p/a[i]}]
            for k in range(2):
                polynomial = {monomial(i, k): p*p*r[k]/a[i]}
                if i == k:
                    polynomial[(0, 0)] = -1j*p/a[i]
                row.append(polynomial)
            rows.append(row)
        mixed.append(rows)
    source_mode = [[{} for _ in range(3)] for _ in range(3)]
    for k, l in itertools.product(range(2), repeat=2):
        source_mode[k+1][l+1][(0, 0)] = Q[k][l]
        power = monomial(k, l)
        source_mode[0][0][power] = source_mode[0][0].get(power, 0)+f[k]*f[l]*Q[k][l]
    if longitudinal:
        source_mode[0][0][(0, 0)] = -1j*sum(Q[k][k]*f[k] for k in range(2))/omega
    for k in range(2):
        source_mode[0][k+1] = source_mode[k+1][0] = {monomial(l): -f[l]*Q[l][k] for l in range(2)}
    answer = {}
    for i, j, c, d in itertools.product(range(2), range(2), range(3), range(3)):
        if P[i][j]:
            product = vertex.polynomial_product(mixed[0][i][c], mixed[1][j][d])
            product = vertex.polynomial_product(product, source_mode[c][d])
            vertex.add_polynomial(answer, product, P[i][j])
    return answer


def prefactor(g):
    a, b, omega = g['a'], g['b'], g['omega']
    scalar_measure_squared = -1/(64*mp.pi**4*a[0]*a[1])
    transverse_integral = 2*mp.pi*1j*mp.sqrt(a[0]*a[1]*b[0]*b[1])/omega
    source_amplitude = 1/mp.sqrt(b[0]*b[1])
    return (1j*2*(2*mp.pi)*omega*scalar_measure_squared
            *transverse_integral*source_amplitude/2)


def hermite_mean(polynomial, g, order):
    if type(order) is not int or order < 3:
        raise ValueError('Hermite rule must integrate quartic polynomials')
    nodes, weights = np.polynomial.hermite.hermgauss(order)
    scales = [complex(mp.exp(1j*mp.pi/4)*mp.sqrt(2/(g['omega']*M))) for M in g['M']]
    return sum(wx*wy*sum(complex(coef)*(scales[0]*x)**i*(scales[1]*y)**j
                        for (i, j), coef in polynomial.items())
               for x, wx in zip(nodes, weights) for y, wy in zip(nodes, weights))/np.pi


def vertex_row(h, U, omega, xi, first, second, c):
    g = background(h, U, omega)
    xi = scalar.finite(xi)
    P, Q = POLS[first], POLS[second]
    polynomial = brinkmann_polynomial(g, xi, P, Q)
    covariance = [1j/(g['omega']*M) for M in g['M']]
    direct = prefactor(g)*vertex.gaussian_expectation(polynomial, covariance)
    expected = -g['omega']**2*curvature_matrix(g, P, Q)*xi**2*(1-xi)**2/(16*mp.pi**2*g['U']**3)
    hermite = prefactor(g)*hermite_mean(polynomial, g, c['vertex']['hermite_order'])
    omitted = prefactor(g)*vertex.gaussian_expectation(brinkmann_polynomial(g, xi, P, Q, False), covariance)
    residual, double_error = scalar.scaled_error(direct, expected), scalar.scaled_error(hermite, expected)
    return {'h': g['h'], 'U': g['U'], 'omega': g['omega'], 'xi': xi,
            'observer_polarization': first, 'source_polarization': second,
            'direct_integrand_before_mass_phase': direct, 'closed_integrand': expected,
            'scaled_error': residual, 'Hermite_scaled_error': double_error,
            'omitted_longitudinal_error': abs(omitted-expected),
            'omitted_Wick_error': abs(direct/2-expected),
            'omitted_momentum_Jacobian_error': abs(direct/g['omega']-expected),
            'omitted_projection_norm_error': abs(2*direct-expected),
            'checks_pass': bool(residual < scalar.finite(c['mp_tolerance']) and double_error < scalar.finite(c['double_tolerance']))}


def mass_argument(z):
    z = finite_complex(z)
    if z.real < 0 or z.imag > 0:
        raise ValueError('Use nonnegative real mass phase with lower-half-plane boundary')
    return z


def mass_function(z):
    z = mass_argument(z)
    return mp.sqrt(mp.pi)*mp.exp(-4j*z)*mp.hyperu(mp.mpf('.5'), -2, 4j*z)/32


def mass_contour(z):
    z = mass_argument(z)
    if z == 0:
        return mp.quad(lambda t: (1+t*t)**(-mp.mpf('3.5')), [0, 1, mp.inf])/16
    if z.real == 0:
        raise ValueError('This rotated numerical contour requires positive Re z')
    integrand = lambda t: mp.exp(-4*z*t*t)/(1-1j*t*t)**mp.mpf('3.5')
    return mp.exp(-4j*z-1j*mp.pi/4)*mp.quad(integrand, [0, 1, mp.inf])/16


def mass_row(argument, c):
    z = mp.mpc(*map(scalar.finite, argument))
    closed, rotated = mass_function(z), mass_contour(z)
    direct = None
    if z.imag < 0:
        def integrand(x):
            w = x*(1-x)
            return w*w*mp.exp(-1j*z/w) if w else mp.mpf(0)
        direct = mp.quad(integrand, [0, mp.mpf('.1'), mp.mpf('.25'), mp.mpf('.5'), mp.mpf('.75'), mp.mpf('.9'), 1])
    error = max(scalar.scaled_error(closed, rotated), 0 if direct is None else scalar.scaled_error(closed, direct))
    return {'z': z, 'Tricomi': closed, 'rotated_contour': rotated, 'damped_xi_integral': direct,
            'scaled_error': error, 'checks_pass': bool(error < scalar.finite(c['mp_tolerance']))}


def finite_part_ratio(r):
    r = finite_complex(r)
    if abs(r) < mp.mpf('.125'):
        return r**3*mp.hyp2f1(1, 1, 4, -r)/6
    x = 1+r
    if x == 0:
        logarithm = 0
    elif x.imag == 0 and x.real < 0:
        logarithm = x*x*(mp.log(-x.real)-1j*mp.pi)/2
    else:
        logarithm = x*x*mp.log1p(r)/2
    return logarithm-r/2-3*r*r/4


def flat_subtracted(q, omega):
    q, omega = finite_complex(q), scalar.finite(omega)
    if omega <= 0 or q.imag > 0:
        raise ValueError('Require omega>0 and the positive-frequency retarded q boundary')
    kappa = q/(2*omega)
    points = [0, mp.mpf('.5'), 1]
    if q.imag == 0 and q.real < -4:
        beta = mp.sqrt(1+4/q.real)
        points = [0, (1-beta)/2, mp.mpf('.5'), (1+beta)/2, 1]
    def integrand(x):
        w = x*(1-x)
        if w == 0:
            return mp.mpf(0)
        a = 1/(2*omega*w)
        return -omega**2*w*w*a*a*finite_part_ratio(kappa/a)/(4*mp.pi**2)
    return mp.quad(integrand, points)


def flat_rows(c):
    rows = []
    for argument, omega in itertools.product(c['flat_q'], c['flat_omega']):
        q = mp.mpc(*map(scalar.finite, argument))
        value = flat_subtracted(q, omega)
        reference = -q*q*fhat_closed(q)/(960*mp.pi**2)
        error = scalar.scaled_error(value, reference)
        spectral_error = None if q.imag else abs(mp.im(value)-mp.pi*tensor_density(-q.real))
        rows.append({'q': q, 'omega': scalar.finite(omega), 'from_lightfront_finite_part': value,
                     'spectral_closed_reference': reference, 'scaled_error': error,
                     'absorptive_threshold_error': spectral_error,
                     'checks_pass': bool(error < scalar.finite(c['mp_tolerance']) and
                                         (spectral_error is None or spectral_error < scalar.finite(c['mp_tolerance'])))})
    laplace = []
    for r in map(scalar.finite, c['laplace_ratios']):
        direct = r**3*mp.quad(lambda t: mp.exp(-t)*mp.hyp1f1(1, 4, -r*t), [0, 1, mp.inf])/6
        reference = finite_part_ratio(r)
        error = scalar.scaled_error(direct, reference)
        laplace.append({'kappa_over_a': r, 'direct_rotated_Laplace': direct,
                        'closed_finite_part': reference, 'scaled_error': error,
                        'checks_pass': bool(error < scalar.finite(c['mp_tolerance']))})
    return {'spectral': rows, 'laplace': laplace}


def local_match(c):
    U1, U2 = map(scalar.finite, c['local_U'])
    if U1 != 2*U2:
        raise ValueError('Richardson control requires halved separation')
    reference = action.setting(1, [1, 0], 1, [])['phase_coefficients_times_pi_m4_over_G']
    beta = F(1, 630)
    phase_factor = F(8)*F(-1, 16)*F(-4)*beta
    rows = []
    for i, name in enumerate(('cross', 'plus')):
        P = POLS[name]
        estimates = [(curvature_matrix(background(1, U, 1), P, P)-4)/U**4 for U in (U1, U2)]
        coefficient = (16*estimates[1]-estimates[0])/15
        phase = coefficient*phase_factor.numerator/phase_factor.denominator
        expected = mp.mpf(reference[i][i].numerator)/reference[i][i].denominator
        rows.append({'polarization': name, 'local_curvature_estimates': estimates,
                     'extrapolated_U4_coefficient': coefficient,
                     'phase_times_pi_m4_over_Gh2omega2': phase,
                     'independent_R4_action_reference': reference[i][i],
                     'absolute_phase_error': abs(phase-expected),
                     'checks_pass': bool(abs(phase-expected) < scalar.finite(c['local_tolerance']))})
    return {'phase_factor_without_pi': phase_factor, 'Beta_5_5': beta, 'rows': rows,
            'global_curved_integral_performed': False}


def kernel(h, U, omega, mass, polarization):
    mass = scalar.mass_value(mass)
    if polarization not in POLS:
        raise ValueError('Unknown polarization')
    g = background(h, U, omega)
    P = POLS[polarization]
    return (-g['omega']**2*curvature_matrix(g, P, P)/(16*mp.pi**2*g['U']**3)
            *mass_function(mass*mass*g['U']/(2*g['omega'])))


def pulse_rows(mass, c):
    p = c['pulse']
    mass, omega, center, width = map(scalar.finite, (mass, p['omega'], p['center'], p['half_width']))
    if mass < 0 or width <= 0 or center <= width:
        raise ValueError('Require positive delay support and nonnegative mass')
    results = {h: [] for h in p['h']}
    for order in p['orders']:
        s, weights = np.polynomial.legendre.leggauss(order)
        totals = {h: {name: [mp.mpc(0), mp.mpc(0)] for name in POLS} for h in p['h']}
        for node, weight in zip(s, weights):
            node, weight = mp.mpf(float(node)), mp.mpf(float(weight))
            U = center+width*node
            envelope = mp.exp(1-1/(1-node*node))
            common = -omega**2*mass_function(mass*mass*U/(2*omega))/(16*mp.pi**2*U**3)
            for h in p['h']:
                g = background(h, U, omega)
                for name, P in POLS.items():
                    factor = curvature_matrix(g, P, P)
                    # One half is the metric-to-stress Kubo coupling, not a fit.
                    measure = width*weight*envelope/2
                    totals[h][name][0] += measure*common*factor
                    totals[h][name][1] += measure*common*(factor-4)
        for h in p['h']:
            results[h].append({'order': order,
                'delta_stress': {name: totals[h][name][0] for name in POLS},
                'curved_minus_flat_delta_stress': {name: totals[h][name][1] for name in POLS}})
    rows = []
    floor, tolerance = map(scalar.finite, (p['scale_floor'], p['relative_tolerance']))
    for h, values in results.items():
        errors = {}
        for field in ('delta_stress', 'curved_minus_flat_delta_stress'):
            errors[field] = {name: abs(values[-1][field][name]-values[-2][field][name])/
                            max(floor, abs(values[-1][field][name]), abs(values[-2][field][name])) for name in POLS}
        rows.append({'h': scalar.finite(h), 'mass': mass, 'omega': omega,
                     'source_U_support': [center-width, center+width], 'rows': values,
                     'last_pair_relative_errors': errors,
                     'checks_pass': bool(max(v for field in errors.values() for v in field.values()) < tolerance),
                     'full_physics_error_bound': None})
    return rows


def task_run(task):
    kind, argument, c = task
    started = time.monotonic()
    with mp.workdps(c['dps']):
        if kind == 'vertex':
            v = c['vertex']
            result = [vertex_row(h, U, w, xi, a, b, c) for h, U, w, xi, a, b in
                      itertools.product(v['h'], v['U'], v['omega'], v['xi'], POLS, POLS)]
        elif kind == 'mass':
            result = mass_row(argument, c)
        elif kind == 'flat':
            result = flat_rows(c)
        elif kind == 'local':
            result = local_match(c)
        elif kind == 'pulse':
            result = pulse_rows(argument, c)
        else:
            raise ValueError('Unknown task')
        return {'kind': kind, 'argument': argument, 'result': result,
                'pid': os.getpid(), 'elapsed_seconds': time.monotonic()-started}


def calculate(config):
    c = config['calculation']
    tasks = [('vertex', None, c), ('flat', None, c), ('local', None, c)]
    tasks += [('mass', argument, c) for argument in c['mass_arguments']]
    tasks += [('pulse', mass, c) for mass in c['pulse']['mass']]
    workers = min(config['resources']['workers'], len(tasks), os.cpu_count() or 1)
    for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[variable] = '1'
    with processes.get_context('spawn').Pool(workers) as pool:
        done = pool.map(task_run, tasks)
    vertex_rows = next(row['result'] for row in done if row['kind'] == 'vertex')
    mass_rows = [row['result'] for row in done if row['kind'] == 'mass']
    flat = next(row['result'] for row in done if row['kind'] == 'flat')
    local = next(row['result'] for row in done if row['kind'] == 'local')
    pulses = [value for row in done if row['kind'] == 'pulse' for value in row['result']]
    negatives = {key: any(row[key] > mp.mpf('1e-10') for row in vertex_rows) for key in
                 ('omitted_longitudinal_error', 'omitted_Wick_error', 'omitted_momentum_Jacobian_error', 'omitted_projection_norm_error')}
    rows = vertex_rows+mass_rows+flat['spectral']+flat['laplace']+local['rows']+pulses
    result = {'vertex_rows': vertex_rows, 'mass_rows': mass_rows, 'flat_checks': flat,
              'local_matching': local, 'pulse_rows': pulses, 'negative_controls_detected': negatives,
              'all_checks_pass': all(row['checks_pass'] for row in rows) and all(negatives.values()),
              'workers_used': workers, 'curved_coincident_contact_terms': None,
              'self_consistent_metric_solution': None, 'black_hole_QNM_shift': None,
              'novelty_claim': False, 'classification': 'Known plane-wave response reconstruction; finite driven stress response'}
    return result, [{key: row[key] for key in ('kind', 'argument', 'pid', 'elapsed_seconds')} for row in done]


def deadline(signum, frame):
    raise TimeoutError('Frozen light-front wall-time budget exceeded')


def main():
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report = {'created_utc': created.isoformat(), 'config_sha256': CONFIG_HASH,
                  'contract_sha256': CONTRACT_HASH, 'script_sha256': digest(Path(__file__).read_bytes()),
                  'dependencies': config['dependencies'], 'new_retained_acquisition_bytes': 0}
        previous = signal.signal(signal.SIGALRM, deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'], report['worker_timings'] = calculate(config)
            report['status'] = 'LIGHTFRONT_RESPONSE_PASSED_NOT_DISCOVERY' if report['result']['all_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(serial(report), indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Ledger exceeds frozen size ceiling')
        path = OUTPUT/f'response_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
                          'error': report.get('error')}, indent=2))
        if report['status'] != 'LIGHTFRONT_RESPONSE_PASSED_NOT_DISCOVERY':
            raise SystemExit(1)


if __name__ == '__main__':
    main()
