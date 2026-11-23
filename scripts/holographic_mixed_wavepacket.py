#!/usr/bin/env python3
"""Finite-source G=0 mixed BKM coefficient, with parallel modular nodes."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing as multiprocessing
from pathlib import Path
import platform
import time

import numpy as np

from holographic_fourpoint_entropy import project, free_connected
from holographic_mixed_preparation import source as mode_source

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-wavepacket-v1'
D = 1.5
ALPHA = math.pi/4
PAIR = None


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def inputs():
    paths = [Path(__file__).resolve(),
             ROOT/'docs/holographic_mixed_wavepacket_argument_20261024.md',
             ROOT/'docs/holographic_mixed_wavepacket_protocol_20261024.md',
             ROOT/'scripts/holographic_fourpoint_entropy.py',
             ROOT/'scripts/holographic_mixed_preparation.py',
             ROOT/'data/derived/holographic-fourpoint-entropy-v1/report.json']
    return {str(p.relative_to(ROOT)): sha(p) for p in paths}


def relative(a, b):
    return float(abs(a-b)/max(abs(a), abs(b), 1e-300))


def source_grid(T, time_order, angles):
    v, w = np.polynomial.legendre.leggauss(time_order)
    t = v+1
    time_weight = w*np.exp(-(1+D)*t-1/t-1/(2-t))
    time_weight /= np.sum(time_weight)
    phi = 2*math.pi*np.arange(angles)/angles
    zeta = np.exp(-(T+t[:, None])+1j*phi[None, :])
    R = math.tan(ALPHA/2)
    wp = 1j*(zeta-1)/(zeta+1)
    eta = (R+wp)/(R-wp)
    u = np.log(abs(eta)).ravel()
    theta = (-np.angle(eta)).ravel()
    jac_without_radial = (2*math.sin(ALPHA)/abs(1-2*math.cos(ALPHA)*zeta+zeta*zeta))**D
    nu = (time_weight[:, None]*jac_without_radial/angles).ravel()
    return u, theta, nu


def pair_arrays(u, theta, nu):
    difference = theta[:, None]-theta[None, :]
    total = theta[:, None]+theta[None, :]
    return (np.cosh(u[:, None]-u[None, :]), np.cos(difference), np.sin(difference),
            np.cos(total), np.sin(total), nu[:, None]*nu[None, :])


def contraction(y):
    cdu, cdiff, sdiff, ctotal, stotal, weight = PAIR
    first = (1-y*y)*cdu
    prefactor = ((1-y*y)/2)**D
    def compute(c, s):
        denominator = first+(1+y*y)*c-2j*y*s
        return complex(prefactor*np.sum(weight*denominator**(-D)))
    return compute(cdiff, sdiff), compute(ctotal, stotal)


def encode(z):
    return [float(z.real), float(z.imag)]


def one_case(T, nt, na, ny, workers):
    global PAIR
    u, theta, nu = source_grid(T, nt, na)
    PAIR = pair_arrays(u, theta, nu)
    cdu, _, _, ctotal, _, weight = PAIR
    Z = float(np.sum(weight*(2*(cdu-ctotal))**(-D)))
    v, w = np.polynomial.legendre.leggauss(ny)
    y, qw = (v+1)/2, w/4  # Q=1/2 integral_0^1; includes dy= dv/2.
    if workers == 1:
        values = list(map(contraction, y))
    else:
        with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context('fork')) as pool:
            values = list(pool.map(contraction, y, chunksize=1))
    same, opposite = np.asarray(values, dtype=complex).T
    summands = qw*(abs(same)**2+abs(opposite)**2)/Z**2
    Q = float(np.sum(summands))
    wrong = complex(np.sum(qw*(same**2+opposite**2))/Z**2)
    checks = []
    if (nt, na, ny) == (16, 24, 64):
        for s in (0., .7, -.7):
            a, b = contraction(math.tanh(math.pi*s))
            checks.append({'s': s, 'same': encode(a), 'opposite': encode(b)})
    mode, _ = mode_source(T, nt, 64)
    row = {'T': T, 'time_order': nt, 'angle_order': na, 'modular_order': ny,
           'source_points': len(nu), 'Zbar': Z, 'mode_Zbar': mode['Zbar'],
           'norm_route_error': relative(Z, mode['Zbar']), 'Q': Q,
           'wrong_nonconjugated_Q': encode(wrong),
           'wrong_conjugation_relative_change': abs(wrong-Q)/abs(Q),
           'zero_time_centered_correlator': float(sum(abs(x)**2 for x in contraction(0.))/Z**2),
           'nu_mass': float(np.sum(nu)), 'theta_min': float(np.min(theta)),
           'theta_max': float(np.max(theta)),
           'max_same_imaginary_scaled': float(np.max(abs(same.imag))/max(np.max(abs(same)), 1e-300)),
           'signed_flow_checks': checks}
    arrays = {'u': u, 'theta': theta, 'nu': nu, 'y': y, 'Q_weights': qw,
              'P_same': same, 'P_opposite': opposite, 'Q_summands': summands}
    PAIR = None
    return row, arrays


def bound():
    T0, L = 1., 12.
    R = math.tan(ALPHA/2)
    m, r = math.tanh(T0/2), math.exp(-T0)
    delta = math.atan(m*(m*m-R*R)/(2*R))
    M = (2*math.sin(ALPHA))**D/(1-r)**(2*D)
    B = M**4*(2**(-2*D)+(4*math.sin(delta)**2)**(-2*D))
    return {'T0': T0, 'L': L, 'delta0': delta, 'M0': M, 'B0': B,
            'uniform_real_s_tail_upper_bound': B*math.exp(-2*math.pi*L)}


def run(directory, workers):
    directory.mkdir(parents=True, exist_ok=False)
    before = inputs()
    old_primary, old_error = project(ALPHA, free_connected)
    closed = 3*math.pi/8-34/35
    schedule = [(T, nt, na, 64) for T in (1., 2., 3., 4.) for nt, na in ((16, 24), (24, 32), (32, 48))]
    schedule += [(T, 32, 48, 96) for T in (1., 2., 3., 4.)]
    schedule += [(1., 32, 64, 96), (1., 48, 64, 96)]
    rows = []
    for T, nt, na, ny in schedule:
        started = time.monotonic()
        row, arrays = one_case(T, nt, na, ny, workers)
        name = f'T{T:.0f}-t{nt:02d}-a{na:02d}-m{ny:02d}.npz'
        path = directory/name
        np.savez_compressed(path, **arrays)
        row.update({'file': name, 'sha256': sha(path), 'seconds': time.monotonic()-started,
                    'difference_from_known_primary': row['Q']-closed})
        rows.append(row)
        print(json.dumps({k: row[k] for k in ('file', 'Q', 'norm_route_error', 'seconds')}), flush=True)
    lookup = {(r['T'], r['time_order'], r['angle_order'], r['modular_order']): r for r in rows}
    def change(a, b):
        return relative(lookup[a]['Q'], lookup[b]['Q'])
    convergence = {
        'T1_angular': change((1., 32, 48, 96), (1., 32, 64, 96)),
        'T1_temporal': change((1., 32, 64, 96), (1., 48, 64, 96)),
        'others_joint_source': [change((T, 24, 32, 64), (T, 32, 48, 64)) for T in (2., 3., 4.)],
        'modular': [change((T, 32, 48, 64), (T, 32, 48, 96)) for T in (1., 2., 3., 4.)]}
    symmetry_errors = []
    for r in rows:
        c = r['signed_flow_checks']
        if c:
            for key in ('same', 'opposite'):
                positive, negative = complex(*c[1][key]), complex(*c[2][key])
                symmetry_errors.append(relative(positive.conjugate(), negative))
    finest = [lookup[(1., 48, 64, 96)]]+[lookup[(T, 32, 48, 96)] for T in (2., 3., 4.)]
    uniform = bound()
    after = inputs()
    gates = {'source_norm_routes': all(r['norm_route_error'] < 1e-8 for r in finest),
             'source_angular_convergence': convergence['T1_angular'] < 2e-5,
             'source_temporal_convergence': convergence['T1_temporal'] < 2e-5,
             'other_source_convergence': max(convergence['others_joint_source']) < 2e-5,
             'modular_convergence': max(convergence['modular']) < 2e-5,
             'same_side_real': max(r['max_same_imaginary_scaled'] for r in rows) < 1e-11,
             'signed_flow_conjugacy': max(symmetry_errors) < 1e-11,
             'wrong_conjugation_detected': max(r['wrong_conjugation_relative_change'] for r in rows) > 1e-3,
             'prior_primary_formula_reused': relative(old_primary, closed) < 1e-12,
             'uniform_tail_threshold': uniform['uniform_real_s_tail_upper_bound'] < 1e-18,
             'inputs_unchanged': before == after}
    report = {'schema': 'holographic-mixed-wavepacket-v1',
              'scope': 'G=0 quadratic affine-wavepacket relative entropy; no full finite-p entropy or order-G coefficient',
              'workers': workers, 'python': platform.python_version(), 'numpy': np.__version__,
              'inputs_before': before, 'inputs_after': after, 'rows': rows,
              'convergence': convergence, 'signed_flow_max_error': max(symmetry_errors),
              'uniform_bound': uniform, 'known_primary_Q': closed,
              'reused_primary_Q': old_primary, 'reused_quad_error_estimate': old_error,
              'gates': gates, 'all_gates_pass': all(gates.values())}
    path = directory/'report.json'
    path.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'report': str(path), 'sha256': sha(path), 'gates': gates}), flush=True)
    return 0 if report['all_gates_pass'] else 2


def scalar_contractions(u, theta, nu, s):
    sigma = 2*math.pi*s
    ch, sh = math.cosh(sigma), math.sinh(sigma)
    output = []
    for kind in ('same', 'opposite'):
        real_parts, imaginary_parts = [], []
        for i in range(len(u)):
            ui, ti, wi = float(u[i]), float(theta[i]), float(nu[i])
            for j in range(len(u)):
                v = ti-float(theta[j]) if kind == 'same' else ti+float(theta[j])
                denominator = 2*complex(math.cosh(ui-float(u[j]))+math.cos(v)*ch, -math.sin(v)*sh)
                term = wi*float(nu[j])*denominator**(-D)
                real_parts.append(term.real)
                imaginary_parts.append(term.imag)
        output.append(complex(math.fsum(real_parts), math.fsum(imaginary_parts)))
    return output


def replay(directory):
    path = directory/'replay.json'
    if path.exists():
        raise FileExistsError(path)
    r = json.loads((directory/'report.json').read_text())
    hashes = r['inputs_before'] == r['inputs_after'] == inputs()
    rows = []
    for row in r['rows']:
        file = directory/row['file']
        hashes = hashes and sha(file) == row['sha256']
        with np.load(file) as a:
            value = math.fsum(float(w)*(abs(complex(x))**2+abs(complex(y))**2)/row['Zbar']**2
                              for w, x, y in zip(a['Q_weights'], a['P_same'], a['P_opposite']))
            controls = []
            for saved in row['signed_flow_checks'][:2]:
                computed = scalar_contractions(a['u'], a['theta'], a['nu'], saved['s'])
                controls.append({'s': saved['s'], 'max_relative_error': max(relative(z, complex(*saved[k])) for z, k in zip(computed, ('same', 'opposite')))})
        rows.append({'file': row['file'], 'Q_sum_error': relative(value, row['Q']), 'scalar_contraction_controls': controls})
        print(json.dumps(rows[-1]), flush=True)
    passed = hashes and all(x['Q_sum_error'] < 1e-12 and all(y['max_relative_error'] < 1e-11 for y in x['scalar_contraction_controls']) for x in rows)
    out = {'schema': 'holographic-mixed-wavepacket-replay-v1',
           'report_sha256': sha(directory/'report.json'), 'hashes_unchanged': hashes,
           'rows': rows, 'pass': passed}
    path.write_text(json.dumps(out, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'replay': str(path), 'sha256': sha(path), 'pass': passed}), flush=True)
    return 0 if passed else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=OUT)
    parser.add_argument('--workers', type=int, default=32)
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('workers must be in1..32')
    raise SystemExit(replay(args.out) if args.replay else run(args.out, args.workers))
