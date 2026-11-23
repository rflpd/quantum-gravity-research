#!/usr/bin/env python3
"""Phase-balanced linear convolution of the existing H=1 finite Mellin sum."""
import argparse
import cmath
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import resource
import time
import traceback
import tracemalloc

import mpmath as mp
import numpy as np
from scipy.fft import fft, ifft, next_fast_len
from scipy.special import gamma, loggamma

import holographic_mellin_inverse as original
from holographic_mixed_complex_exchange import log_domain, pole, GRIDS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-mellin-convolution-v1'
PILOT = ROOT/'data/derived/holographic-mixed-complex-exchange-v1'
BUDGET = ROOT/'data/derived/holographic-mixed-mellin-budget-v1/combined.json'
D = 1.5
CP = 8*D**2/gamma(D)**2
C0 = 2*D**2*gamma(2*D-1)/gamma(D)**4
THREADS = ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')
LARGE = dict(count=4096, step=.03, cutoff=160., contour=.25)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(p, obj):
    with p.open('x') as stream:
        json.dump(obj, stream, indent=2, allow_nan=False)
        stream.write('\n')


def pair(z):
    return [float(complex(z).real), float(complex(z).imag)]


def compensated(v):
    return complex(math.fsum(float(z.real) for z in v),
                   math.fsum(float(z.imag) for z in v))


def normalized(a, b):
    return abs(a-b)/(1+abs(b))


def inputs():
    paths = ['scripts/holographic_mixed_mellin_convolution.py',
             'docs/holographic_mixed_mellin_convolution_next_20261024.md',
             'docs/holographic_mixed_mellin_convolution_protocol_20261024.md',
             'scripts/holographic_mellin_inverse.py',
             'scripts/holographic_mixed_complex_exchange.py',
             str(BUDGET.relative_to(ROOT)), str((PILOT/'report.json').relative_to(ROOT))]
    previous = json.loads((PILOT/'report.json').read_text())
    for p, digest in previous['inputs'].items():
        if sha(ROOT/p) != digest:
            raise AssertionError('Frozen prior input changed: '+p)
    for row in previous['cases']:
        if sha(PILOT/row['file']) != row['sha256']:
            raise AssertionError('Frozen array changed: '+row['file'])
    return {p: sha(ROOT/p) for p in paths}


@lru_cache(maxsize=4)
def grid(count, step, cutoff, contour):
    if not isinstance(count, int) or count < 2:
        raise ValueError('At least two reduced-amplitude poles required')
    if not all(math.isfinite(x) for x in (step, cutoff, contour)) or not (step > 0 and cutoff > 0 and 0 < contour < .5):
        raise ValueError('Invalid finite lattice')
    start = time.monotonic()
    n = math.ceil(cutoff/step)
    x = step*np.arange(-n, n+1)
    z = step*np.arange(-2*n, 2*n+1)
    alpha = contour+1j*x
    t = 4*contour+2j*z
    spectral = np.zeros(len(z), dtype=complex)
    weights = original.pole_weights(D, count)
    for m, weight in enumerate(weights):
        spectral += weight/(t-2*m)
    result = dict(n=n, x=x, z=z, alpha=alpha, spectral=spectral,
                  log_ab=2*loggamma(alpha), log_c=2*loggamma(D-2*contour-1j*z),
                  build_seconds=time.monotonic()-start)
    for value in result.values():
        if isinstance(value, np.ndarray):
            value.flags.writeable = False
    return result


def sequences(lu, lv, settings):
    log_domain(lu, lv)
    g = grid(**settings)
    p, q = lu.imag, (lu-lv).imag
    lam = (max(0., p, q)+min(0., p, q))/2
    if max(abs(lam), abs(p-lam), abs(q-lam)) >= math.pi:
        raise ValueError('Balanced factors outside Gamma strip')
    with np.errstate(over='raise', invalid='raise', under='ignore'):
        A = np.exp(g['log_ab']-(p-lam)*g['x']+1j*g['x']*lu.real)
        B = np.exp(g['log_ab']-(q-lam)*g['x']+1j*g['x']*(lu-lv).real)
        C = np.exp(g['log_c']-lam*g['z'])
    if not all(np.all(np.isfinite(a)) for a in (A, B, C)):
        raise ArithmeticError('Nonfinite balanced factor')
    return g, A, B, C, lam


def linear(A, B, size):
    return ifft(fft(A, size, workers=1)*fft(B, size, workers=1), workers=1)[:len(A)+len(B)-1]


def seed(lu, lv, settings, pad_multiplier=1, wrong=None):
    start = time.monotonic()
    g, A, B, C, lam = sequences(lu, lv, settings)
    size = next_fast_len(len(C))*pad_multiplier
    if wrong == 'circular':
        size = len(A)
        def conv(a, b):
            return np.resize(ifft(fft(a, size, workers=1)*fft(b, size, workers=1), workers=1), len(C))
    else:
        def conv(a, b):
            return linear(a, b, size)
    V = conv(g['alpha']*A, g['alpha']*B)
    W = conv(A, B)
    if wrong == 'missing_third_tilt':
        C = np.exp(g['log_c'])
    terms = C*(CP*g['spectral']*V-C0*W)
    external = cmath.exp(settings['contour']*(2*lu-lv))*settings['step']**2/(4*math.pi**2)
    fixed = external*compensated(terms)
    result = fixed+pole(lv)
    if not all(math.isfinite(v) for z in (fixed, result) for v in (z.real, z.imag)):
        raise ArithmeticError('Nonfinite seed')
    diag = {'lambda': lam, 'fft_size': size, 'n': g['n'],
            'sum_sequence_length': len(C), 'fixed': pair(fixed),
            'leading_pole': pair(pole(lv)), 'sum_abs_final_terms': float(abs(external)*np.sum(abs(terms))),
            'factor_maxima': [float(max(abs(a))) for a in (A, B, C)],
            'seconds': time.monotonic()-start}
    return result, diag


def full(lu, lv, settings, pad_multiplier=1):
    pairs = ((lu, lv), (lv, lu), (-lu, lv-lu))
    prefactors = (1., cmath.exp(D*(lu-lv)), cmath.exp(D*lu))
    values, diagnostics = [], []
    for (a, b), prefactor in zip(pairs, prefactors):
        value, diag = seed(a, b, settings, pad_multiplier)
        values.append(prefactor*value)
        diagnostics.append(diag)
    return np.asarray(values), compensated(values), diagnostics


def tiled_seed(lu, lv, settings):
    g, A, B, C, lam = sequences(lu, lv, settings)
    m = len(A)
    rows = []
    columns = np.arange(m)[None, :]
    for start in range(0, m, 32):
        stop = min(start+32, m)
        indices = np.arange(start, stop)[:, None]+columns
        terms = (A[start:stop, None]*B[None, :]*C[indices]
                 *(CP*g['alpha'][start:stop, None]*g['alpha'][None, :]*g['spectral'][indices]-C0))
        # NumPy sums within short row blocks; compensated outer combination.
        rows.extend(complex(z) for z in np.sum(terms, axis=1))
    external = cmath.exp(settings['contour']*(2*lu-lv))*settings['step']**2/(4*math.pi**2)
    return external*compensated(rows)+pole(lv)


def high_precision_full(lu, lv, settings):
    with mp.workdps(80):
        lu, lv = mp.mpc(lu), mp.mpc(lv)
        c, h = mp.mpf(settings['contour']), mp.mpf(settings['step'])
        n = math.ceil(settings['cutoff']/settings['step'])
        d = mp.mpf('1.5')
        xs = [h*k for k in range(-n, n+1)]
        zs = [h*k for k in range(-2*n, 2*n+1)]
        alphas = [c+1j*x for x in xs]
        weights = [mp.mpf(1)]
        for m in range(1, settings['count']):
            weights.append(weights[-1]*(m-d)**2/(m*(m+1)))
        spectral = [mp.fsum(weights[m]/(4*c+2j*z-2*m) for m in range(len(weights))) for z in zs]
        ga = [mp.gamma(a)**2 for a in alphas]
        gc = [mp.gamma(d-2*c-1j*z)**2 for z in zs]
        cp = 8*d*d/mp.gamma(d)**2
        c0 = 2*d*d*mp.gamma(2*d-1)/mp.gamma(d)**4
        def evaluate(u, v):
            terms = [ga[i]*ga[j]*gc[i+j]*(cp*alphas[i]*alphas[j]*spectral[i+j]-c0)
                     *mp.exp(1j*xs[i]*u+1j*xs[j]*(u-v))
                     for i in range(len(xs)) for j in range(len(xs))]
            fixed = mp.exp(c*(2*u-v))*h*h/(4*mp.pi**2)*mp.fsum(terms)
            residue = 0 if v == 0 else 2*d*d*(v/mp.tanh(v/2)-2)
            return fixed+residue
        values = [evaluate(lu, lv), mp.exp(d*(lu-lv))*evaluate(lv, lu),
                  mp.exp(d*lu)*evaluate(-lu, lv-lu)]
        return [[mp.nstr(v.real, 70), mp.nstr(v.imag, 70)] for v in values]


def small_case(job):
    lu, lv, contour = job
    settings = dict(count=32, step=.25, cutoff=1., contour=contour)
    reference = high_precision_full(lu, lv, settings)
    expected = np.asarray([complex(float(a), float(b)) for a, b in reference])
    actual, value, diagnostics = full(lu, lv, settings)
    error = max(max(normalized(a, b) for a, b in zip(actual, expected)),
                normalized(value, compensated(expected)))
    return {'logs': [pair(lu), pair(lv)], 'settings': settings, 'reference80': reference,
            'channels': [pair(v) for v in actual], 'max_normalized_error': error,
            'pass': bool(error < 5e-12), 'diagnostics': diagnostics}


def saved_case(row):
    with np.load(PILOT/row['file']) as arrays:
        lu, lv = map(complex, arrays['logs'])
        expected = arrays['channels']
    settings = GRIDS[row['grid']]
    start = time.monotonic()
    actual, value, diagnostics = full(lu, lv, settings)
    _, crossed, _ = full(lv, lu, settings)
    _, conjugate, _ = full(lu.conjugate(), lv.conjugate(), settings)
    error = float(max(abs(actual-expected)))
    cross_error = normalized(cmath.exp(D*(lu-lv))*crossed, value)
    conjugate_error = normalized(conjugate.conjugate(), value)
    return {'source_file': row['file'], 'source_sha256': row['sha256'],
            'tuple': row['tuple'], 's': row['s'], 'grid': row['grid'],
            'logs': [pair(lu), pair(lv)], 'channels': [pair(v) for v in actual],
            'total': pair(value), 'channel_absolute_error': error,
            'total_absolute_error': abs(value-complex(*row['F1'])),
            'crossing_normalized_error': cross_error, 'conjugacy_normalized_error': conjugate_error,
            'pass': bool(error < 2e-11 and abs(value-complex(*row['F1'])) < 2e-11
                         and max(cross_error, conjugate_error) < 2e-11),
            'seconds': time.monotonic()-start, 'diagnostics': diagnostics}


def large_case(job):
    label, lu, lv, direct = job
    grid.cache_clear()
    tracemalloc.start()
    start = time.monotonic()
    grid_data = grid(**LARGE)
    build_time = time.monotonic()-start
    start = time.monotonic()
    actual, value, diagnostics = full(lu, lv, LARGE)
    traced_fft_time = time.monotonic()-start
    traced_peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    fft_peak_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
    start = time.monotonic()
    repeated, _, _ = full(lu, lv, LARGE)
    fft_time = time.monotonic()-start
    repeat_error = max(normalized(a, b) for a, b in zip(actual, repeated))
    alternate, _, _ = full(lu, lv, LARGE, pad_multiplier=2)
    padding_error = max(normalized(a, b) for a, b in zip(actual, alternate))
    direct_error, direct_time, direct_channels = None, None, None
    if direct:
        start = time.monotonic()
        pairs = ((lu, lv), (lv, lu), (-lu, lv-lu))
        prefactors = (1., cmath.exp(D*(lu-lv)), cmath.exp(D*lu))
        reference = [pref*tiled_seed(a, b, LARGE) for (a, b), pref in zip(pairs, prefactors)]
        direct_time = time.monotonic()-start
        direct_error = max(normalized(a, b) for a, b in zip(actual, reference))
        direct_channels = [pair(v) for v in reference]
    n = grid_data['n']
    return {'label': label, 'logs': [pair(lu), pair(lv)], 'settings': LARGE,
            'channels': [pair(v) for v in actual], 'total': pair(value),
            'alternate_padding_channels': [pair(v) for v in alternate],
            'padding_normalized_error': padding_error, 'tiled_reference_channels': direct_channels,
            'tiled_normalized_error': direct_error,
            'pass': bool(max(padding_error, repeat_error) < 5e-11 and (direct_error is None or direct_error < 5e-11)),
            'grid_build_seconds': build_time, 'three_channel_fft_seconds': fft_time,
            'traced_three_channel_fft_seconds': traced_fft_time, 'repeat_normalized_error': repeat_error,
            'tiled_three_channel_seconds': direct_time,
            'tracemalloc_grid_and_fft_peak_bytes': traced_peak,
            'process_peak_rss_after_fft_bytes': fft_peak_rss,
            'process_peak_rss_final_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024,
            'cached_grid_numpy_bytes': sum(x.nbytes for x in grid_data.values() if isinstance(x, np.ndarray)),
            'hypothetical_one_square_complex128_bytes': 16*(2*n+1)**2,
            'diagnostics': diagnostics}


def controls():
    settings = dict(count=32, step=.25, cutoff=1., contour=.25)
    lu, lv = complex(-1, 4.8), complex(-.2)
    correct = seed(lu, lv, settings)[0]
    circular = seed(lu, lv, settings, wrong='circular')[0]
    tilt = seed(lu, lv, settings, wrong='missing_third_tilt')[0]
    rejected = 0
    for a, b in ((2j*math.pi, 0j), (0j, 7j)):
        try:
            seed(a, b, settings)
        except ValueError:
            rejected += 1
    for bad in (dict(count=1, step=.25, cutoff=1., contour=.25),
                dict(count=32, step=0., cutoff=1., contour=.25),
                dict(count=32, step=.25, cutoff=1., contour=.5)):
        try:
            grid(**bad)
        except ValueError:
            rejected += 1
    gates = {'circular_control_detected': abs(circular-correct) > 1e-6,
             'missing_tilt_control_detected': abs(tilt-correct) > 1e-6,
             'invalid_inputs_rejected': rejected == 5}
    return {'correct': pair(correct), 'wrong_circular': pair(circular), 'wrong_tilt': pair(tilt),
            'circular_difference': abs(circular-correct), 'tilt_difference': abs(tilt-correct),
            'gates': gates, 'all_pass': all(gates.values())}


def safe_job(task):
    kind, job = task
    try:
        return {'kind': kind, 'result': {'small': small_case, 'saved': saved_case, 'large': large_case}[kind](job)}
    except Exception:
        return {'kind': kind, 'failure': traceback.format_exc(), 'job': repr(job)}


def run(workers):
    OUT.mkdir(parents=True, exist_ok=False)
    initial = inputs()
    start = time.monotonic()
    dump(OUT/'launch.json', {'inputs': initial, 'workers_cap': workers,
                           'thread_environment': {k: os.environ[k] for k in THREADS}})
    checks = controls()
    dump(OUT/'controls.json', checks)
    stages, used_workers = {}, {}
    pairs = [(complex(-1), complex(-.2)), (complex(-1, .5), complex(-.2, -.7)),
             (complex(-1, -.5), complex(-.2, .7)), (complex(-1, 4.8), complex(-.2)),
             (complex(-1, -4.8), complex(-.2))]
    small = [(u, v, c) for u, v in pairs for c in (.25, .30)]
    previous = json.loads((PILOT/'report.json').read_text())
    large = []
    for row in previous['cases']:
        if row['grid'] != 'base':
            continue
        with np.load(PILOT/row['file']) as arrays:
            lu, lv = map(complex, arrays['logs'])
        large.append((f"tuple{row['tuple']}-s{row['s']}", lu, lv, row['tuple'] == 0 and row['s'] == .3))
    combined = json.loads(BUDGET.read_text())
    eta = combined['constants']['eta']['float']
    ur = combined['constants']['bounding_ur']['float']
    vr = combined['constants']['bounding_vr']['float']
    t = 2*math.pi-eta-.02
    large.extend([('synthetic-lu-phase', complex(ur, t), complex(vr), True),
                  ('synthetic-lv-phase', complex(ur), complex(vr, t), False)])
    allowed = checks['all_pass']
    for kind, jobs in (('small', small), ('saved', previous['cases']), ('large', large)):
        if not allowed:
            break
        count = min(workers, len(jobs))
        used_workers[kind] = count
        with ProcessPoolExecutor(max_workers=count, mp_context=multiprocessing.get_context('fork')) as pool:
            rows = list(pool.map(safe_job, [(kind, job) for job in jobs], chunksize=1))
        dump(OUT/(kind+'.json'), rows)
        stages[kind] = rows
        allowed = all('result' in r and r['result']['pass'] for r in rows)
        print(json.dumps({'stage': kind, 'cases': len(rows), 'workers': count, 'pass': allowed}), flush=True)
    gates = dict(checks['gates'])
    for kind in ('small', 'saved', 'large'):
        gates[kind+'_all_cases'] = kind in stages and all('result' in r and r['result']['pass'] for r in stages[kind])
    gates['inputs_unchanged'] = initial == inputs()
    report = {'schema': 1, 'inputs': initial, 'worker_counts': used_workers, 'gates': gates,
              'all_pass': all(gates.values()), 'seconds': time.monotonic()-start,
              'artifacts': {p.name: sha(p) for p in OUT.iterdir() if p.is_file()},
              'scope': 'Finite-case qualification of exact finite-lattice convolution; not uniform floating-error proof',
              'full_source_Q1_computed': False, 'full_source_quadrature_bounded': False,
              'floating_error_uniformly_bounded': False, 'bulk_reconstruction_complete': False,
              'memory_measurement': 'tracemalloc includes grid+FFT Python/NumPy traced allocations; RSS includes interpreter and inherited state; neither is a portable total-workspace theorem'}
    dump(OUT/'report.json', report)
    print(json.dumps(report))
    return 0 if report['all_pass'] else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=32)
    args = parser.parse_args()
    if not 1 <= args.workers <= 32 or any(os.environ.get(k) != '1' for k in THREADS):
        raise ValueError('Use1..32workers and all six scientific thread variables1')
    raise SystemExit(run(args.workers))
