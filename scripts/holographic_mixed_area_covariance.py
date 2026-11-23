#!/usr/bin/env python3
"""Between-sector fixed-area covariance; no replica or shape target is read."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import platform
import time
import traceback

import numpy as np

from holographic_mixed_metric import potentials, ALPHA

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/holographic-mixed-area-covariance-v1'
THREAD_KEYS = ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
               'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')
CONFIGS = (('theta64', 'theta', 64, 64, 24, None),
           ('theta96', 'theta', 96, 96, 24, None),
           ('Y10', 'Y', 96, 96, 24, 10.),
           ('Y12', 'Y', 128, 96, 24, 12.),
           ('modes16', 'theta', 96, 96, 16, None))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def json_safe(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f'Unsupported JSON value: {type(value).__name__}')


def write_json(path, value):
    with path.open('x') as handle:
        json.dump(value, handle, indent=2, default=json_safe, allow_nan=False)
        handle.write('\n')


def rel(a, b):
    return float(np.linalg.norm(np.asarray(a)-b)/max(
        np.linalg.norm(a), np.linalg.norm(b), 1e-300))


def inputs():
    prior = ROOT/'data/derived/holographic-mixed-metric-v1/report.json'
    old = json.loads(prior.read_text())
    if not old['all_pass']:
        raise ValueError('Upstream metric gates failed')
    for name, expected in old['inputs'].items():
        if sha(ROOT/name) != expected:
            raise ValueError(f'Upstream input changed: {name}')
    paths = list(old['inputs']) + [str(prior.relative_to(ROOT)),
        'scripts/holographic_mixed_area_covariance.py',
        'docs/holographic_mixed_area_covariance_argument_20261024.md',
        'docs/holographic_mixed_area_covariance_protocol_20261024.md',
        'docs/holographic_mixed_metric_review_20261024.md',
        'docs/holographic_mixture_energy_constraint_20261001.md',
        'data/derived/holographic-quantum-static-v1/1408.3203v3.txt']
    return {name: sha(ROOT/name) for name in paths}


def case(job):
    T, config = job
    label, coordinate, order, radial, last, limit = config
    xx, ww = np.polynomial.legendre.leggauss(order)
    c = 1/math.sin(ALPHA)
    if coordinate == 'theta':
        theta, tw = (xx+1)*math.pi/4, ww*math.pi/4
        u = np.cos(theta)
        y = np.arctanh(np.sin(theta))
        weights = 2*tw/u
        r = np.sqrt(c*c-u*u)/u
        tangent2 = np.sin(theta)**2
    else:
        y, weights = (xx+1)*limit/2, ww*limit
        u = 1/np.cosh(y)
        r = np.sqrt(c*c*np.cosh(y)**2-1)
        tangent2 = np.tanh(y)**2
    av = np.asarray([potentials(T, 0., float(ri), radial, last)[0][0] for ri in r])
    h = -av*tangent2/(r*r)
    gamma = float(np.dot(weights, h*h)/32)
    arrays = {'Y': y, 'weights': weights, 'r': r, 'a': av, 'h': h}
    row = {'T': T, 'configuration': label, 'coordinate': coordinate,
           'order': order, 'radial_order': radial, 'mode_cutoff': last,
           'limit': limit, 'Gamma': gamma}
    if T == 0:
        q = c/u
        exact = 12*(q*q-c*c)/(q**3*(q+1))
        arrays['primary_exact_h'] = exact
        row['primary_profile_error'] = rel(h, exact)
        row['primary_integral_error'] = rel(gamma, np.dot(weights, exact*exact)/32)
    return row, arrays


def branch_diagnostic(T, arrays):
    h, w = arrays['h'], arrays['weights']
    gamma = float(np.dot(w, h*h)/32)
    rows, extrapolations = [], []
    for p in (.25, .5, .75):
        coefficients = []
        for G in (.004, .002, .001):
            a = np.sqrt(1+G*h)
            m = 1-p+p*a
            b = np.sqrt(1+p*G*h)
            coefficient = float(np.dot(w, h*h/(4*(a+1)**2*(m+b))))
            stable_gap = -G*p*(1-p)*coefficient
            direct_gap = float(np.dot(w, m-b)/(4*G))
            coefficients.append(coefficient)
            rows.append({'T': T, 'p': p, 'G': G, 'gap': stable_gap,
                         'direct_gap': direct_gap, 'coefficient': coefficient,
                         'direct_relative_error': rel(stable_gap, direct_gap),
                         'limit_relative_error': rel(coefficient, gamma)})
        errors = np.abs(np.asarray(coefficients)-gamma)
        extrapolations.append({'T': T, 'p': p,
            'halving_ratios': (errors[1:]/errors[:-1]).tolist(),
            'Richardson': 2*coefficients[2]-coefficients[1],
            'Richardson_error': rel(2*coefficients[2]-coefficients[1], gamma)})
    return rows, extrapolations


def run(directory, workers):
    if not 1 <= workers <= 32:
        raise ValueError('Use 1 through32workers')
    if any(os.environ.get(key) != '1' for key in THREAD_KEYS):
        raise ValueError('Set all six numerical-library thread variables to1')
    frozen = inputs()
    directory.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()
    rows, branches, extrapolations = [], [], []
    try:
        jobs = [(T, config) for T in range(5) for config in CONFIGS]
        with ProcessPoolExecutor(max_workers=min(workers, len(jobs)),
                mp_context=multiprocessing.get_context('spawn')) as pool:
            for row, arrays in pool.map(case, jobs):
                path = directory/f"T{row['T']}-{row['configuration']}.npz"
                np.savez_compressed(path, **arrays)
                row.update({'file': path.name, 'sha256': sha(path)})
                rows.append(row)
                if row['configuration'] == 'theta96':
                    br, ex = branch_diagnostic(row['T'], arrays)
                    branches.extend(br)
                    extrapolations.extend(ex)
        comparisons = []
        for T in range(5):
            local = {r['configuration']: r for r in rows if r['T'] == T}
            best = local['theta96']['Gamma']
            comparisons.append({'T': T, 'Gamma': best,
                'theta_refinement': rel(best, local['theta64']['Gamma']),
                'Y10_error': rel(best, local['Y10']['Gamma']),
                'Y12_error': rel(best, local['Y12']['Gamma']),
                'mode_refinement': rel(best, local['modes16']['Gamma']),
                'mean_quadratic_p2G': -best, 'between_covariance_p2G': best})
        gates = {
            'positive_finite': all(np.isfinite(r['Gamma']) and r['Gamma'] > 0 for r in rows),
            'theta_refinement': max(r['theta_refinement'] for r in comparisons) < 1e-8,
            'Y10_independent_measure': max(r['Y10_error'] for r in comparisons) < 1e-8,
            'Y12_independent_measure': max(r['Y12_error'] for r in comparisons) < 1e-8,
            'mode_refinement': max(r['mode_refinement'] for r in comparisons) < 1e-8,
            'primary_profile': max(r.get('primary_profile_error', 0.) for r in rows) < 1e-11,
            'primary_integral': max(r.get('primary_integral_error', 0.) for r in rows) < 1e-11,
            'branch_negative': all(r['gap'] < 0 for r in branches),
            'branch_rationalization': max(r['direct_relative_error'] for r in branches) < 5e-6,
            'branch_small_G': max(r['limit_relative_error'] for r in branches if r['G'] == .001) < .01,
            'branch_halving': all(.35 < x < .65 for r in extrapolations for x in r['halving_ratios']),
            'branch_extrapolation': max(r['Richardson_error'] for r in extrapolations) < 1e-5,
            'inputs_unchanged': inputs() == frozen}
        report = {'schema': 1, 'scope': 'Conditional between-sector covariance of fixed-area q^2 term only',
            'primary_label': 'T0 means primary, not zero-gap source',
            'inputs': frozen, 'workers_requested': workers, 'workers_used': min(workers, len(jobs)),
            'thread_env': {key: os.environ.get(key) for key in THREAD_KEYS},
            'python': platform.python_version(), 'numpy': np.__version__,
            'cases': rows, 'comparisons': comparisons, 'branch_diagnostics': branches,
            'extrapolations': extrapolations, 'seconds': time.monotonic()-start,
            'gates': gates, 'all_pass': all(gates.values())}
        write_json(directory/'report.json', report)
        print(json.dumps({'all_pass': report['all_pass'], 'gates': gates,
                          'seconds': report['seconds'], 'coefficients': comparisons}, default=json_safe))
        return 0 if report['all_pass'] else 2
    except Exception:
        (directory/'failure.txt').write_text(traceback.format_exc())
        raise


def replay(directory):
    path = directory/'report.json'
    report = json.loads(path.read_text())
    errors, geometry_errors = [], []
    hashes_ok = True
    for row in report['cases']:
        file = directory/row['file']
        hashes_ok = hashes_ok and sha(file) == row['sha256']
        with np.load(file) as a:
            replayed = math.fsum(float(w)*float(h)**2/32 for w, h in zip(a['weights'], a['h']))
            errors.append(rel(replayed, row['Gamma']))
            geometric = []
            C = 1/math.sin(ALPHA)
            for y, r, av in zip(a['Y'], a['r'], a['a']):
                er = C*C*math.cosh(float(y))*math.sinh(float(y))/float(r)
                geometric.append(-float(av)*er**2/(1+float(r)**2)**2)
            geometry_errors.append(rel(geometric, a['h']))
    gates = {'case_hashes': hashes_ok, 'inputs_unchanged': inputs() == report['inputs'],
             'scalar_contraction': max(errors) < 1e-12, 'geometric_pullback': max(geometry_errors) < 1e-12}
    receipt = {'report_sha256': sha(path), 'max_scalar_error': max(errors),
               'max_geometry_error': max(geometry_errors), 'gates': gates,
               'all_pass': all(gates.values())}
    write_json(directory/'replay.json', receipt)
    print(json.dumps(receipt))
    return 0 if receipt['all_pass'] else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=OUT)
    parser.add_argument('--workers', type=int, default=32)
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    raise SystemExit(replay(args.output) if args.replay else run(args.output, args.workers))
