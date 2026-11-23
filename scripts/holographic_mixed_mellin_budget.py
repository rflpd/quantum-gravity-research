#!/usr/bin/env python3
"""Complex Mellin error formulas; no new correlator or source integration."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from fractions import Fraction
import hashlib
import json
import math
import os
from pathlib import Path
import time

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-mellin-budget-v1'
PILOT = ROOT/'data/derived/holographic-mixed-complex-exchange-v1'
THREADS = ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')
RATIOS = ('0.6', '0.72', '0.8', '0.88', '0.92', '0.96')
D = mp.mpf('1.5')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    with path.open('x') as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write('\n')


def scalar(x):
    return {'decimal': mp.nstr(x, 55), 'float': float(x)}


def relative(a, b):
    return abs(a-b)/max(abs(a), abs(b), mp.mpf('1e-200'))


def validate(a, b, eta):
    if not all(mp.isfinite(v) for v in (a, b, eta)):
        raise ValueError('Finite contour and phase margin required')
    if not (0 < a < mp.mpf('.5') and 0 < b < mp.mpf('.5') and 0 < eta <= 2*mp.pi):
        raise ValueError('Contour or phase outside proven domain')


def moment(a, k):
    if a <= 0 or abs(k) >= mp.pi:
        raise ValueError('Tilted moment outside absolute-convergence domain')
    return mp.gamma(2*a)/(2*mp.cos(k/2))**(2*a)


def amplitude(a, b):
    gap = min(2*(a+b), 2-2*(a+b))
    W = mp.gamma(2*D)/mp.gamma(D+1)**2
    P = 8*D**2*W/(mp.gamma(D)**2*gap)
    C0 = 2*D**2*mp.gamma(2*D-1)/mp.gamma(D)**4
    return P, C0


@lru_cache(maxsize=20000)
def _absolute(a, b, eta, precision):
    # Precision is part of the cache key; no binary64 numerical inputs here.
    validate(a, b, eta)
    g = mp.sin(eta/4)
    J0a = mp.gamma(2*a)/(2*g)**(2*a)
    J2a = mp.gamma(2*a+2)/(2*g)**(2*a+2)
    J0b = mp.gamma(2*b)/(2*g)**(2*b)
    J2b = mp.gamma(2*b+2)/(2*g)**(2*b+2)
    B3 = mp.gamma(D-a-b)**2*g**(-2*(D-a-b))
    P, C0 = amplitude(a, b)
    weighted = mp.sqrt(J0a*J2a*J0b*J2b)
    return (B3*(P*weighted+C0*J0a*J0b),
            B3*8*D**2/mp.gamma(D)**2*weighted)


def absolute(a, b, eta):
    return _absolute(a, b, eta, mp.mp.dps)


def spatial(a, b, ur, vr):
    return (mp.exp((a+b)*ur-b*vr)
            +mp.exp((D-b)*ur+(a+b-D)*vr)
            +mp.exp((D-a)*ur-b*vr))


def mesh(h, c, r, eta, ur=None, vr=None):
    validate(c-r, c+r, eta)
    rho = 1/mp.expm1(2*mp.pi*r/h)
    axes = ((c-r, c), (c+r, c), (c, c-r), (c, c+r))
    corners = [(a, b) for a in (c-r, c+r) for b in (c-r, c+r)]
    def term(a, b):
        return absolute(a, b, eta)[0]*(1 if ur is None else spatial(a, b, ur, vr))
    return rho*mp.fsum(term(a, b) for a, b in axes)+rho**2*mp.fsum(term(a, b) for a, b in corners)


def window(h, n, c, eta):
    validate(c, c, eta)
    d, g, gw = eta/4, mp.sin(eta/4), mp.sin(eta/8)
    A0 = mp.gamma(c)**2*gw**(-2*c)
    A2 = mp.gamma(c+1)**2*gw**(-2*c-2)
    dfactor = h/(2*mp.pi)*mp.coth(d*h/2)
    tfactor = h/mp.pi*mp.exp(-d*(n+1)*h)/(-mp.expm1(-d*h))
    P, C0 = amplitude(c, c)
    return mp.gamma(D-2*c)**2*g**(-2*(D-2*c))*2*dfactor*tfactor*(P*A0*A2+C0*A0**2)


def budget(count, step, cutoff, contour, eta, ur=None, vr=None):
    h, length, c = map(mp.mpf, (step, cutoff, contour))
    validate(c, c, eta)
    if not isinstance(count, int) or count < 2 or not mp.isfinite(h) or h <= 0 or not mp.isfinite(length) or length <= 0:
        raise ValueError('Invalid retained count, step or cutoff')
    if (ur is None) != (vr is None) or (ur is not None and not all(mp.isfinite(v) for v in (ur, vr))):
        raise ValueError('Both finite spatial logs or neither are required')
    # For pilot floats, reproduce its binary64 ceil convention exactly.
    # Prospective string inputs use their stated decimal mesh exactly.
    n = (math.ceil(cutoff/step) if isinstance(step, float) and isinstance(cutoff, float)
         else math.ceil(Fraction(str(cutoff))/Fraction(str(step))))
    shifts = [min(c, mp.mpf('.5')-c)*mp.mpf(r) for r in RATIOS]
    mesh_value, shift = min((mesh(h, c, r, eta, ur, vr), r) for r in shifts)
    factor = 1 if ur is None else spatial(c, c, ur, vr)
    pole_value = absolute(c, c, eta)[1]/(16*(count-1)**4)*factor
    window_value = window(h, n, c, eta)*factor
    return {'pole': pole_value, 'mesh': mesh_value, 'window': window_value,
            'sum': pole_value+mesh_value+window_value, 'shift': shift,
            'n': n, 'actual_cutoff': n*h}


def domain():
    T, alpha = mp.mpf(1), mp.pi/4
    radius = mp.sin(alpha)/mp.sinh(T)
    gamma = mp.atan2(mp.sin(alpha)*mp.coth(T), mp.cos(alpha))
    beta = mp.atan(radius)
    delta, epsilon = mp.pi/2-gamma-beta, gamma-beta
    return {'delta': delta, 'epsilon': epsilon, 'ustar': mp.asinh(radius),
            'eta': 4*delta+2*epsilon}


def one_moment(job):
    atext, ktext, increment, precision = job
    start = time.monotonic()
    with mp.workdps(precision):
        a, k = mp.mpf(atext), mp.mpf(ktext)
        # Independently integrate the original Gamma density, with the
        # polynomial factor explicit rather than using recurrence.
        def integrand(x):
            density = abs(mp.gamma(a+1j*x))**2
            polynomial = 1 if increment == 0 else a*a+x*x
            return density*polynomial*mp.cosh(k*x)/mp.pi
        value = mp.quad(integrand, [0, 1, 4, 12, mp.inf])
        exact = moment(a+increment/2, k)
        error = relative(value, exact)
        return {'a': atext, 'k': ktext, 'increment': increment, 'dps': precision,
                'quadrature': scalar(value), 'identity': scalar(exact),
                'relative_error': scalar(error), 'pass': bool(error < mp.mpf('1e-35')),
                'seconds': time.monotonic()-start}


def checks(workers):
    start = time.monotonic()
    jobs = [(a, k, j, 60) for a in ('.2', '.25', '.3') for k in ('0', '.5', '-2') for j in (0, 2)]
    jobs += [('.25', '-2', j, 90) for j in (0, 2)]
    workers = min(workers, len(jobs))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(one_moment, jobs))
    with mp.workdps(60):
        envelope_ratio = mp.mpf(0)
        for atext in ('.2', '.25', '.3'):
            for ktext in ('0', '.5', '-2'):
                a, k = mp.mpf(atext), mp.mpf(ktext)
                eta = 2*(mp.pi-abs(k))
                d, gw = eta/4, mp.sin(eta/8)
                for j in (0, 2):
                    A = mp.gamma(a+j/2)**2*gw**(-2*a-j)
                    for xtext in ('0', '.1', '-.1', '1', '-1', '10', '-10', '50', '-50'):
                        x = mp.mpf(xtext)
                        lhs = abs(mp.gamma(a+j/2+1j*x))**2*mp.exp(-k*x)
                        envelope_ratio = max(envelope_ratio, lhs/(A*mp.exp(-d*abs(x))))
        from holographic_mellin_error_budget import absolute_kernel_bound
        real_errors = [relative(absolute(mp.mpf(a), mp.mpf(b), 2*mp.pi)[0],
                                absolute_kernel_bound(mp.mpf(a), mp.mpf(b)))
                       for a, b in (('.2', '.3'), ('.25', '.25'), ('.01', '.49'))]
        split_error = mp.mpf(0)
        split_ok = True
        for p, q in ((mp.mpf('2'), mp.mpf('-1')), (mp.mpf('-4'), mp.mpf('-2')), (mp.mpf('1'), mp.mpf('5'))):
            eta = 2*mp.pi-max(abs(p), abs(q), abs(p-q))
            lam = (max(0, p, q)+min(0, p, q))/2
            split_ok &= max(abs(lam), abs(p-lam), abs(q-lam)) <= mp.pi-eta/2
            for x, y in ((-2, 3), (5, -1), (1, 1)):
                split_error = max(split_error, relative(mp.exp(-p*x-q*y),
                    mp.exp(-(p-lam)*x)*mp.exp(-(q-lam)*y)*mp.exp(-lam*(x+y))))
        invalid = [(0, '.25', 1), ('.25', '.5', 1), ('.25', '.25', 0), ('.25', '.25', 7)]
        rejected = 0
        for a, b, eta in invalid:
            try:
                validate(mp.mpf(a), mp.mpf(b), mp.mpf(eta))
            except ValueError:
                rejected += 1
        gates = {'direct_moments': all(r['pass'] for r in rows),
                 'euler_envelope': bool(envelope_ratio <= 1),
                 'real_limit': bool(max(real_errors) < mp.mpf('1e-40')),
                 'phase_split': bool(split_ok and split_error < mp.mpf('1e-40')),
                 'reject_invalid_domain': rejected == len(invalid)}
        return {'rows': rows, 'max_envelope_ratio': scalar(envelope_ratio),
                'max_real_limit_relative_error': scalar(max(real_errors)),
                'max_phase_split_relative_error': scalar(split_error),
                'gates': gates, 'all_pass': all(gates.values()), 'workers': workers,
                'seconds': time.monotonic()-start, 'script_sha256': sha(Path(__file__)),
                'scope': 'Independent numerical checks of analytic formulas; not interval proofs'}


def build():
    start = time.monotonic()
    paths = ['scripts/holographic_mixed_mellin_budget.py',
             'docs/holographic_mixed_mellin_budget_argument_20261024.md',
             'docs/holographic_mixed_mellin_budget_protocol_20261024.md',
             'docs/holographic_mixed_mellin_budget_review_20261024.md',
             'docs/holographic_mixed_domain_budget_review_20261024.md',
             'docs/holographic_mixed_interacting_contour_review_20261024.md',
             'docs/holographic_mellin_inverse_review_20261001.md',
             'data/derived/holographic-mixed-mellin-budget-v1/checks.json',
             'data/derived/holographic-mixed-complex-exchange-v1/report.json']
    inputs = {p: sha(ROOT/p) for p in paths}
    checked = json.loads((OUT/'checks.json').read_text())
    if checked['script_sha256'] != sha(Path(__file__)) or not checked['all_pass']:
        raise AssertionError('Formula checks missing, stale or failed')
    pilot = json.loads((PILOT/'report.json').read_text())
    for p, digest in pilot['inputs'].items():
        if sha(ROOT/p) != digest:
            raise AssertionError('Frozen pilot input changed: '+p)
    precision_error = mp.mpf(0)
    point_rows = []
    point_budgets = {}
    for row in pilot['cases']:
        path = PILOT/row['file']
        if sha(path) != row['sha256']:
            raise AssertionError('Frozen pilot array changed: '+str(path))
        with np.load(path) as arrays:
            lu, lv = map(complex, arrays['logs'])
        results = []
        for precision in (60, 90):
            with mp.workdps(precision):
                ur, vr = mp.mpf(lu.real), mp.mpf(lv.real)
                p, q = mp.mpf(lu.imag), mp.mpf(lu.imag)-mp.mpf(lv.imag)
                eta = 2*mp.pi-max(abs(p), abs(q), abs(p-q))
                r = budget(**pilot['grids'][row['grid']], eta=eta, ur=ur, vr=vr)
                results.append(r)
                if precision == 90:
                    encoded = {k: v if isinstance(v, int) else scalar(v) for k, v in r.items()}
                    point_rows.append({'tuple': row['tuple'], 's': row['s'], 'grid': row['grid'],
                        'array_sha256': row['sha256'], 'phase_margin': scalar(eta), 'bounds': encoded})
        with mp.workdps(90):
            precision_error = max(precision_error, *(relative(results[0][k], results[1][k]) for k in ('pole', 'mesh', 'window', 'sum')))
        point_budgets[(row['tuple'], row['s'], row['grid'])] = results[1]['sum']
    comparisons = []
    for i in (0, 1):
        for s in (0., .3, -.3):
            base = next(r for r in pilot['cases'] if (r['tuple'], r['s'], r['grid']) == (i, s, 'base'))
            refined = next(r for r in pilot['cases'] if (r['tuple'], r['s'], r['grid']) == (i, s, 'refined'))
            delta = abs(complex(*base['F1'])-complex(*refined['F1']))
            bound = point_budgets[(i, s, 'base')]+point_budgets[(i, s, 'refined')]
            comparisons.append({'tuple': i, 's': s, 'saved_difference': delta,
                                'covered_bound_sum': float(bound), 'consistent': bool(delta <= bound)})
    candidates = []
    by_precision = []
    for precision in (60, 90):
        with mp.workdps(precision):
            constants = domain()
            eta = constants['eta']
            table = []
            for count in (512, 1024, 2048, 4096):
                for h in ('.04', '.03', '.02'):
                    for cutoff in ('10', '12', '20', '40', '60', '80', '120', '160', '240'):
                        values = budget(count, h, cutoff, '.25', eta)
                        table.append(values)
                        if precision == 90:
                            entries = (2*values['n']+1)**2
                            candidates.append({'count': count, 'step': h, 'cutoff': cutoff,
                                'contour': '.25', 'bounds_per_unit_spatial_factor': {k: v if isinstance(v, int) else scalar(v) for k, v in values.items()},
                                'lattice_entries': entries, 'one_complex128_matrix_bytes': 16*entries,
                                'naive_pole_terms_times_entries': count*entries})
            by_precision.append(table)
            if precision == 90:
                support = {k: scalar(v) for k, v in constants.items()}
                support['K_at_c_quarter'] = scalar(absolute(mp.mpf('.25'), mp.mpf('.25'), eta)[0])
    with mp.workdps(90):
        for a, b in zip(*by_precision):
            precision_error = max(precision_error, *(relative(a[k], b[k]) for k in ('pole', 'mesh', 'window', 'sum')))
    selections = []
    for target in (1e-6, 1e-8, 1e-10):
        allowed = [r for r in candidates if r['bounds_per_unit_spatial_factor']['sum']['float'] <= target]
        # Resource policy fixed here before bounds are run: least retained
        # entries, then least naive pole work. This is not an F1 fit.
        choice = min(allowed, key=lambda r: (r['lattice_entries'], r['naive_pole_terms_times_entries'])) if allowed else None
        selections.append({'target_per_unit_spatial_factor': target, 'candidate': choice})
    gates = {'formula_checks': checked['all_pass'], 'pilot_hashes': True,
             'precision_refinement': bool(precision_error < mp.mpf('1e-40')),
             'saved_pilot_differences_consistent': all(r['consistent'] for r in comparisons),
             'all_partial_bounds_positive': all(r['bounds_per_unit_spatial_factor']['sum']['float'] > 0 for r in candidates)}
    return {'schema': 1, 'inputs': inputs, 'scope': 'Exact-arithmetic complex Mellin pole/mesh/window estimates',
            'bound_evaluation': '60/90 digit mpmath, not outward intervals', 'support': support,
            'pointwise_rows': point_rows, 'pilot_consistency': comparisons, 'candidates': candidates,
            'resource_selections': selections, 'max_precision_relative_change': scalar(precision_error),
            'gates': gates, 'all_pass': all(gates.values()), 'seconds': time.monotonic()-start,
            'candidate_lattices_allocated': False, 'new_F1_values_computed': False,
            'source_or_modular_integration_bounded': False, 'floating_error_bounded': False,
            'explicit_residue_numerical_error_bounded': False, 'total_entropy_error_certified': False,
            'bulk_reconstruction_complete': False, 'higher_G_control': False, 'novelty_established': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checks-only', action='store_true')
    parser.add_argument('--workers', type=int, default=20)
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        raise ValueError('Workers must lie in 1..32')
    if any(os.environ.get(k) != '1' for k in THREADS):
        raise ValueError('Set all six scientific thread variables to1')
    OUT.mkdir(parents=True, exist_ok=True)
    filename = 'checks.json' if args.checks_only else 'report.json'
    if (OUT/filename).exists():
        raise FileExistsError(OUT/filename)
    result = checks(args.workers) if args.checks_only else build()
    dump(OUT/filename, result)
    print(json.dumps({'file': str(OUT/filename), 'all_pass': result['all_pass'],
                      'gates': result['gates'], 'seconds': result['seconds']}))
    return 0 if result['all_pass'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
