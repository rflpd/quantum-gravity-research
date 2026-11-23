#!/usr/bin/env python3
"""Mixed Euclidean preparation: mode dictionary and normalized entropy controls.

No replica coefficient is read. Each run refuses to overwrite its output.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import platform

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / 'data/derived/holographic-mixed-preparation-v1'
DELTA = 1.5


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    paths = [Path(__file__).resolve(),
             ROOT / 'docs/holographic_mixed_preparation_argument_20261024.md',
             ROOT / 'docs/holographic_mixed_preparation_protocol_20261024.md',
             ROOT / 'docs/holographic_bulk_source_argument_20261001.md',
             ROOT / 'data/derived/holographic-expansion-audit-v1/1904.01584v2.txt']
    return {str(p.relative_to(ROOT)): sha(p) for p in paths}


def rel(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return float(np.linalg.norm(a-b) / max(np.linalg.norm(a), np.linalg.norm(b), 1e-300))


def time_grid(order):
    v, w = np.polynomial.legendre.leggauss(order)
    s = v + 1
    weights = w * np.exp(-s-1/s-1/(2-s))
    return s, weights


def source(T, order, endpoint):
    s, w = time_grid(order)
    omega = DELTA + 2*np.arange(endpoint+1)
    integrals = np.exp(-omega[:, None]*s) @ w
    amplitudes = np.ones(endpoint+1)
    for n in range(1, endpoint+1):
        amplitudes[n] = amplitudes[n-1]*(DELTA+n-1)/n
    ratios = amplitudes * np.exp(-2*np.arange(endpoint+1)*T) * integrals/integrals[0]
    Zbar = float(np.dot(ratios, ratios))
    x = math.exp(-4*T)
    tail = 4*x**(endpoint+1)*((endpoint+2)-(endpoint+1)*x)/(1-x)**2
    b0 = math.exp(-DELTA*T)*float(integrals[0])
    row = {'T': T, 'time_order': order, 'mode_endpoint': endpoint,
           'Zbar': Zbar, 'primary_fidelity': 1/Zbar,
           'primary_trace_distance': math.sqrt(max(0., 1-1/Zbar)),
           'mode_tail_bound': tail, 'b0': b0, 'primary_amplitude_rescaling': 1/b0,
           'all_weights_nonnegative': bool(np.all(w >= 0)),
           'zero_weights': int(np.sum(w == 0)), 'weight_sum': float(np.sum(w))}
    return row, {'s': s, 'weights': w, 'omega': omega, 'integrals': integrals,
                 'amplitude_ratios': ratios}


def direct_cylinder(T, order, angle_order):
    s, w = time_grid(order)
    v, av = np.polynomial.legendre.leggauss(angle_order)
    angle = math.pi*(v+1)
    total_time = 2*T+s[:, None]+s[None, :]
    angular = np.zeros_like(total_time)
    for phi, weight in zip(angle, av/2):
        angular += weight*(2*(np.cosh(total_time)-math.cos(phi)))**(-DELTA)
    Z = float(w @ angular @ w)
    b0 = math.exp(-DELTA*T)*float(np.dot(w, np.exp(-DELTA*s)))
    return {'T': T, 'time_order': order, 'angle_order': angle_order,
            'Zbar': Z/b0**2}


def hessian(p, d):
    terms = []
    for i, pi in enumerate(p):
        for j, pj in enumerate(p):
            weight = 1/pi if i == j else (math.log(pi)-math.log(pj))/(pi-pj)
            terms.append(float(abs(d[i, j])**2)*weight)
    return math.fsum(terms)


def entropy(rho):
    if np.linalg.norm(rho-rho.conj().T) > 1e-11 or abs(np.trace(rho)-1) > 1e-11:
        raise ValueError('Not a normalized Hermitian density matrix')
    vals = np.linalg.eigvalsh(rho)
    if np.min(vals) <= 0:
        raise ValueError('The finite entropy check requires strict positivity')
    return float(-np.dot(vals, np.log(vals)))


def finite_case(q, n, label, alpha, beta):
    ad = np.diag(np.sqrt(np.arange(1, n)), -1)
    a = ad.T
    probability = (1-q)*q**np.arange(n)
    probability /= np.sum(probability)
    C0 = np.diag(np.sqrt(probability)).astype(complex)
    rho = np.diag(probability)

    def create(C):
        br = (ad @ C-math.sqrt(q)*C @ a.T)/math.sqrt(1-q)
        bl = (C @ ad.T-math.sqrt(q)*a @ C)/math.sqrt(1-q)
        return alpha*br + beta*bl

    C1 = create(C0)
    C2 = create(C1)
    R1, R2 = C1 @ C1.conj().T, C2 @ C2.conj().T
    Z, z2 = float(np.trace(R1).real), float(np.trace(R2).real)
    d = R1/Z-rho
    Alinear = -2*Z*Z*d
    Aexp = (R2-z2*rho)/Z**2
    K = -np.log(probability)
    k = float(np.dot(K, np.diag(d).real))
    shift = float(np.dot(K, np.diag(Aexp).real))
    H = hessian(probability, d)
    Qsubtracted = hessian(probability, R1)/(2*Z*Z)-.5

    def affine(p):
        return rho+p*d

    def linear(lam):
        return (rho+lam*R1)/(1+lam*Z)

    def exponential_in_p(p):
        lam = p/(Z*(1-p))
        W = rho+lam*R1+.5*lam*lam*R2
        return W/np.trace(W).real

    identities = []
    for lam in (.01, .1, .5):
        p = lam*Z/(1+lam*Z)
        flag = np.concatenate([math.sqrt(1-p)*C0, math.sqrt(p/Z)*C1], axis=1)
        identities.append({'lambda': lam, 'p': p,
                           'ensemble_error': rel(linear(lam), affine(p)),
                           'flag_error': rel(flag @ flag.conj().T, affine(p))})
    S0 = entropy(rho)
    def relative_entropy(r):
        return -entropy(r)+float(np.dot(K, np.diag(r).real))
    D0 = relative_entropy(rho)
    expected = {'affine': {'S': -H, 'D': H},
                'linear_lambda': {'S': -Z*Z*(H+2*k), 'D': Z*Z*H},
                'exponential_p': {'S': shift-H, 'D': H}}
    steps = []
    for h in (1e-3, 5e-4, 2.5e-4):
        values = {}
        errors = {}
        for name, path in (('affine', affine), ('linear_lambda', linear),
                           ('exponential_p', exponential_in_p)):
            plus, minus = path(h), path(-h)
            S2 = (entropy(plus)+entropy(minus)-2*S0)/h**2
            D2 = (relative_entropy(plus)+relative_entropy(minus)-2*D0)/h**2
            values[name] = {'S': S2, 'D': D2}
            for quantity, numeric in (('S', S2), ('D', D2)):
                target = expected[name][quantity]
                errors[name+'_'+quantity] = abs(numeric-target)/max(1., abs(target))
        numeric_Alinear = (linear(h)+linear(-h)-2*rho)/h**2
        numeric_Aexp = (exponential_in_p(h)+exponential_in_p(-h)-2*rho)/h**2
        steps.append({'h': h, 'curvatures': values, 'errors': errors,
                      'linear_acceleration_error': rel(numeric_Alinear, Alinear),
                      'exponential_acceleration_error': rel(numeric_Aexp, Aexp)})
    row = {'q': q, 'cutoff': n, 'label': label, 'Z': Z, 'z2': z2,
           'H': H, 'k': k, 'exponential_entropy_acceleration_shift': shift,
           'Q_from_crosscut_subtraction': Qsubtracted,
           'subtraction_identity_error': abs(Qsubtracted-H/2)/max(1., abs(H/2)),
           'wrong_unsubtracted_Q_error': abs(Qsubtracted+.5-H/2),
           'expected_curvatures': expected, 'identities': identities, 'steps': steps}
    arrays = {'C0': C0, 'C1': C1, 'C2': C2, 'R1': R1, 'R2': R2,
              'probability': probability, 'tangent': d,
              'linear_acceleration': Alinear, 'exponential_acceleration': Aexp}
    return row, arrays


def save_arrays(directory, name, arrays, row):
    path = directory/name
    np.savez_compressed(path, **arrays)
    row.update({'file': name, 'sha256': sha(path)})


def run(directory):
    directory.mkdir(parents=True, exist_ok=False)
    before = inputs()
    modes = []
    for T in (.5, 1., 2., 3.):
        for order in (48, 64, 96):
            for N in (16, 32, 64):
                row, arrays = source(T, order, N)
                save_arrays(directory, f'source-T{T:.1f}-o{order:02d}-N{N:02d}.npz', arrays, row)
                modes.append(row)
    direct = [direct_cylinder(T, order, angle)
              for T in (.5, 1., 2., 3.) for order, angle in ((32, 64), (48, 96), (64, 128))]
    lookup = {(r['T'], r['time_order'], r['mode_endpoint']): r for r in modes}
    for r in direct:
        reference = lookup[(r['T'], 96, 64)]['Zbar']
        r['mode_route_relative_difference'] = abs(r['Zbar']-reference)/reference
    finite = []
    for q in (.4, .7):
        for n in (12, 20):
            for label, alpha, beta in (('right', 1., 0.),
                                       ('complex', math.sqrt(.6), math.sqrt(.4)*(.6+.8j))):
                row, arrays = finite_case(q, n, label, alpha, beta)
                save_arrays(directory, f'finite-q{q:.1f}-n{n:02d}-{label}.npz', arrays, row)
                finite.append(row)
    after = inputs()
    source_changes = [rel(lookup[(T, 64, N)]['Zbar'], lookup[(T, 96, N)]['Zbar'])
                      for T in (.5, 1., 2., 3.) for N in (16, 32, 64)]
    gates = {
        'source_weights_nonnegative_positive_total': all(r['all_weights_nonnegative'] and r['weight_sum'] > 0 for r in modes),
        'time_quadrature_convergence': max(source_changes) < 1e-10,
        'analytic_finest_mode_tail': max(r['mode_tail_bound'] for r in modes if r['mode_endpoint'] == 64) < 1e-40,
        'direct_cylinder_normalization': max(r['mode_route_relative_difference'] for r in direct if r['time_order'] == 64) < 1e-9,
        'finite_exact_ensemble_and_flag': all(max(v['ensemble_error'], v['flag_error']) < 1e-12 for r in finite for v in r['identities']),
        'crosscut_hessian_subtraction': all(r['subtraction_identity_error'] < 1e-11 for r in finite),
        'omitted_normalization_control': all(r['wrong_unsubtracted_Q_error'] > .49 for r in finite),
        'spectral_entropy_curvatures': all(max(r['steps'][-1]['errors'].values()) < 1e-3 for r in finite),
        'normalization_accelerations': all(max(r['steps'][-1]['linear_acceleration_error'], r['steps'][-1]['exponential_acceleration_error']) < 1e-4 for r in finite),
        'different_entropy_paths_detected': all(abs(r['exponential_entropy_acceleration_shift']) > 1e-3 for r in finite),
        'inputs_unchanged': before == after,
    }
    report = {'schema': 'holographic-mixed-preparation-v1',
              'scope': 'G=0 smooth wavepacket preparation and finite reduced entropy controls; no physical order-G coefficient',
              'python': platform.python_version(), 'numpy': np.__version__,
              'inputs_before': before, 'inputs_after': after, 'mode_rows': modes,
              'direct_cylinder_rows': direct, 'finite_rows': finite,
              'max_final_source_quadrature_change': max(source_changes),
              'gates': gates, 'all_gates_pass': all(gates.values())}
    path = directory/'report.json'
    path.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'report': str(path), 'sha256': sha(path), 'gates': gates}, indent=2))
    return 0 if report['all_gates_pass'] else 2


def scalar_partial_trace(C):
    n = len(C)
    out = np.empty((n, n), dtype=complex)
    for i in range(n):
        for j in range(n):
            terms = [complex(C[i, k])*complex(C[j, k]).conjugate() for k in range(C.shape[1])]
            out[i, j] = complex(math.fsum(v.real for v in terms), math.fsum(v.imag for v in terms))
    return out


def replay(directory):
    output = directory/'replay.json'
    if output.exists():
        raise FileExistsError(output)
    report = json.loads((directory/'report.json').read_text())
    hash_ok = report['inputs_before'] == report['inputs_after'] == inputs()
    rows = []
    source_rows = []
    for row in report['mode_rows']:
        path = directory/row['file']
        hash_ok = hash_ok and sha(path) == row['sha256']
        with np.load(path) as arrays:
            norm = math.fsum(float(x)**2 for x in arrays['amplitude_ratios'])
        source_rows.append({'file': row['file'], 'norm_replay_error': rel(norm, row['Zbar'])})
    for row in report['finite_rows']:
        path = directory/row['file']
        hash_ok = hash_ok and sha(path) == row['sha256']
        with np.load(path) as a:
            R1, R2 = scalar_partial_trace(a['C1']), scalar_partial_trace(a['C2'])
            Z = math.fsum(complex(R1[i, i]).real for i in range(len(R1)))
            z2 = math.fsum(complex(R2[i, i]).real for i in range(len(R2)))
            rho = np.diag(a['probability'])
            d, acc = R1/Z-rho, (R2-z2*rho)/Z**2
            errors = [rel(R1, a['R1']), rel(R2, a['R2']), rel(d, a['tangent']),
                      rel(acc, a['exponential_acceleration'])]
        rows.append({'file': row['file'], 'max_scalar_replay_error': max(errors)})
    worst = max([r['max_scalar_replay_error'] for r in rows]
                +[r['norm_replay_error'] for r in source_rows])
    result = {'schema': 'holographic-mixed-preparation-replay-v1',
              'report_sha256': sha(directory/'report.json'), 'hashes_unchanged': hash_ok,
              'finite_rows': rows, 'source_rows': source_rows,
              'maximum_replay_error': worst, 'pass': hash_ok and worst < 1e-12}
    output.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'replay': str(output), 'sha256': sha(output),
                      'maximum_error': worst, 'pass': result['pass']}, indent=2))
    return 0 if result['pass'] else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=DEFAULT_OUT)
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    raise SystemExit(replay(args.out) if args.replay else run(args.out))
