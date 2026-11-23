#!/usr/bin/env python3
"""Normalized bilocal rejection sampling; exploratory interacting variance pilot."""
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

import mpmath as mp
import numpy as np

import holographic_mixed_mellin_convolution as conv
import holographic_mixed_precise_assembly as precise
from holographic_mixed_complex_exchange import TUPLES, geometry as saved_geometry

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-sampling-v3'
D, T, ALPHA, L = 1.5, 1., math.pi/4, 3.
XL = math.tanh(math.pi*L)
Q0_PRIMARY = 3*math.pi/8-34/35
Q0_REFERENCE = .3587542816760448
Q1_PRIMARY = .12264401624268727
SETTINGS = dict(count=4096, step=.03, cutoff=160., contour=.25)
TIME_ENVELOPE = math.exp(-2*math.sqrt(1+D)-.5)*(1+64*np.finfo(float).eps)
PAIR_ENVELOPE = (1-math.exp(-2*T))**(-2*D)*(1+64*np.finfo(float).eps)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def python_scalar(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError('Unsupported JSON value: '+type(value).__name__)


def encode(value):
    return json.dumps(value, default=python_scalar, allow_nan=False)


def dump(p, data):
    with p.open('x') as stream:
        json.dump(data, stream, indent=2, allow_nan=False, default=python_scalar)
        stream.write('\n')


def inputs(review=False):
    names = ['scripts/holographic_mixed_sampling.py',
        'scripts/holographic_mixed_sampling_v3.py',
        'docs/holographic_mixed_sampling_v3_correction_20261024.md',
        'docs/holographic_mixed_sampling_argument_20261024.md',
        'docs/holographic_mixed_sampling_protocol_20261024.md',
        'scripts/holographic_mixed_mellin_convolution.py',
        'scripts/holographic_mixed_precise_assembly.py',
        'scripts/holographic_mixed_complex_exchange.py',
        'data/derived/holographic-mixed-preparation-v1/report.json',
        'data/derived/holographic-mixed-wavepacket-v1/report.json',
        'data/derived/holographic-primary-matching-v1/report.json',
        'data/derived/holographic-mixed-mellin-budget-v1/combined.json']
    if review:
        names += ['docs/holographic_mixed_sampling_review_20261024.md']
    return {p: sha(ROOT/p) for p in names}


def mean_se(values):
    values = np.asarray(values, float)
    return {'mean': math.fsum(map(float, values))/len(values),
            'empirical_se': float(np.std(values, ddof=1)/math.sqrt(len(values))),
            'sample_std': float(np.std(values, ddof=1)),
            'min': float(np.min(values)), 'max': float(np.max(values)), 'n': len(values)}


class Sampler:
    def __init__(self, rng):
        self.rng = rng
        self.stats = {'time_proposals': 0, 'time_accepted_in_batches': 0,
                      'pair_proposals': 0, 'pair_accepted_in_batches': 0,
                      'max_time_probability': 0., 'max_pair_probability': 0.}

    def dw(self, count):
        pieces, have = [], 0
        while have < count:
            n = min(32768, max(256, 4*(count-have)))
            t = 2*self.rng.random(n)
            with np.errstate(divide='ignore', under='ignore'):
                p = np.exp(-(1+D)*t-1/t-1/(2-t))/TIME_ENVELOPE
            if np.max(p) > 1+1e-12 or not np.all(np.isfinite(p)):
                raise ArithmeticError('Time rejection envelope failed')
            ok = self.rng.random(n) < p
            self.stats['time_proposals'] += n
            self.stats['time_accepted_in_batches'] += int(np.sum(ok))
            self.stats['max_time_probability'] = max(self.stats['max_time_probability'], float(np.max(p)))
            take = t[ok][:count-have]
            pieces.append(take)
            have += len(take)
        t = np.concatenate(pieces)
        return np.column_stack((t, 2*math.pi*self.rng.random(count)))

    def pairs(self, count):
        pieces, have = [], 0
        while have < count:
            n = min(32768, max(256, math.ceil((count-have)*PAIR_ENVELOPE*1.05)))
            proposal = self.dw(2*n).reshape(n, 2, 2)
            p = cylinder_pair(proposal)/PAIR_ENVELOPE
            if np.max(p) > 1+1e-12 or not np.all(np.isfinite(p)):
                raise ArithmeticError('Pair rejection envelope failed')
            ok = self.rng.random(n) < p
            self.stats['pair_proposals'] += n
            self.stats['pair_accepted_in_batches'] += int(np.sum(ok))
            self.stats['max_pair_probability'] = max(self.stats['max_pair_probability'], float(np.max(p)))
            take = proposal[ok][:count-have]
            pieces.append(take)
            have += len(take)
        return np.concatenate(pieces)

    def four(self, count):
        labels = self.pairs(2*count).reshape(count, 4, 2)
        x = XL*self.rng.random(count)
        return labels, x


def cylinder_pair(labels):
    r = np.exp(-2*T-labels[:, 0, 0]-labels[:, 1, 0])
    return (1-2*r*np.cos(labels[:, 0, 1]-labels[:, 1, 1])+r*r)**(-D)


def coordinates(labels):
    zeta = np.exp(-T-labels[..., 0]+1j*labels[..., 1])
    R = math.tan(ALPHA/2)
    w = 1j*(zeta-1)/(zeta+1)
    eta = (R+w)/(R-w)
    u, theta = np.log(abs(eta)), -np.angle(eta)
    J = (2*math.sin(ALPHA)/abs(1-2*math.cos(ALPHA)*zeta+zeta*zeta))**D
    return u, theta, J


def thermal_logs(u, theta, x):
    sigma = 2*np.arctanh(np.asarray(x))
    angles = np.column_stack((math.pi+theta[:, 0], math.pi-theta[:, 1], theta[:, 2], -theta[:, 3]))
    angles = angles-1j*sigma[:, None]*np.asarray([1, 1, 0, 0])
    pairs = ((0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2))
    den = np.asarray([2*(np.cosh(u[:, a]-u[:, b])-np.cos(angles[:, a]-angles[:, b])) for a, b in pairs]).T
    ell = np.log(den)
    S, A, B = ell[:, 0]+ell[:, 1], ell[:, 2]+ell[:, 3], ell[:, 4]+ell[:, 5]
    lu, lv = S-A, B-A
    margin = 2*math.pi-np.maximum.reduce((abs(lu.imag), abs(lv.imag), abs((lu-lv).imag)))
    if not np.all(np.isfinite(den)) or np.min(margin) <= 0:
        raise ArithmeticError('Source geometry outside finite reviewed domain')
    return lu, lv, margin


def source_logs(labels, x):
    u, theta, J = coordinates(labels)
    return thermal_logs(u, theta, x)


def primary_logs(x):
    z = math.sin(ALPHA)**2*(1-np.asarray(x)**2)
    return (2*np.log(z)).astype(complex), (2*np.log1p(-z)).astype(complex)


def free_value(lu, lv):
    return np.exp(D*lu)+np.exp(D*(lu-lv))


def preflight():
    OUT.mkdir(parents=True, exist_ok=False)
    initial = inputs()
    start = time.monotonic()
    rng = np.random.Generator(np.random.PCG64(2026102411))
    initial_rng = rng.bit_generator.state
    sampler = Sampler(rng)
    labels = sampler.dw(2*32768).reshape(32768, 2, 2)
    k = cylinder_pair(labels)
    u, theta, J = coordinates(labels)
    thermal = J[:, 0]*J[:, 1]*(2*(np.cosh(u[:, 0]-u[:, 1])-np.cos(theta[:, 0]+theta[:, 1])))**(-D)
    identity_error = float(max(abs(k-thermal)/abs(k)))
    mode_report = json.loads((ROOT/'data/derived/holographic-mixed-preparation-v1/report.json').read_text())
    norm = next(r['Zbar'] for r in mode_report['mode_rows'] if (r['T'], r['time_order'], r['mode_endpoint']) == (1., 96, 64))
    norm_stats = mean_se(k)
    geometry_error = 0.
    for i in (0, 1):
        for s in (0., .3, -.3):
            _, old = saved_geometry(i, s)
            a, b, _ = source_logs(np.asarray([TUPLES[i]]), np.asarray([math.tanh(math.pi*s)]))
            geometry_error = max(geometry_error, abs(a[0]-old['logs'][0]), abs(b[0]-old['logs'][1]))
    x_primary = np.asarray([0., .3, .8, .99])
    a, b, _ = thermal_logs(np.zeros((4, 4)), np.full((4, 4), math.pi-ALPHA), x_primary)
    pa, pb = primary_logs(x_primary)
    primary_error = float(max(max(abs(a-pa)), max(abs(b-pb))))
    labels, x = sampler.four(65536)
    lu, lv, margins = source_logs(labels, x)
    pu, pv = primary_logs(x)
    f0, p0 = free_value(lu, lv), free_value(pu, pv)
    plain = XL/2*f0.real
    controlled = Q0_PRIMARY+XL/2*(f0-p0).real
    free_stats = mean_se(controlled)
    np.savez_compressed(OUT/'preflight-free.npz', plain=plain, controlled=controlled)
    gates = {'cylinder_thermal_pair_identity': identity_error < 2e-12,
             'mode_norm_statistical_diagnostic': abs(norm_stats['mean']-norm) < 6*norm_stats['empirical_se']+1e-6,
             'retained_geometry': geometry_error < 2e-12,
             'primary_geometry': primary_error < 2e-12,
             'free_integral_statistical_diagnostic': abs(free_stats['mean']-Q0_REFERENCE) < 6*free_stats['empirical_se']+1e-6,
             'rejection_envelopes': max(sampler.stats['max_pair_probability'], sampler.stats['max_time_probability']) <= 1+1e-12,
             'finite_free_values': bool(np.all(np.isfinite(controlled))),
             'inputs_unchanged': initial == inputs()}
    report = {'inputs': initial, 'seed': 2026102411, 'rng_engine': 'NumPy PCG64',
              'numpy': np.__version__, 'python': platform.python_version(),
              'rng_initial': initial_rng, 'rng_final': rng.bit_generator.state,
              'sampler': sampler.stats, 'time_envelope': TIME_ENVELOPE, 'pair_envelope': PAIR_ENVELOPE,
              'pair_identity_max_relative_error': identity_error, 'norm_reference': norm, 'norm_check': norm_stats,
              'geometry_max_absolute_error': geometry_error, 'primary_geometry_max_absolute_error': primary_error,
              'free_reference': Q0_REFERENCE, 'free_plain': mean_se(plain), 'free_controlled': free_stats,
              'minimum_phase_margin': float(min(margins)), 'gates': gates, 'all_pass': all(gates.values()),
              'seconds': time.monotonic()-start, 'arrays_sha256': sha(OUT/'preflight-free.npz'),
              'statistical_gates_are_rigorous_confidence_statements': False,
              'interacting_values_computed': False}
    dump(OUT/'preflight.json', report)
    print(encode({'all_pass': report['all_pass'], 'gates': gates, 'seconds': report['seconds'],
                      'free_controlled': free_stats, 'pair_identity_error': identity_error}))
    return 0 if report['all_pass'] else 2


def evaluate(job):
    index, lu, lv, pu, pv, contour, precision = job
    try:
        settings = {**SETTINGS, 'contour': contour}
        source = precise.full(lu, lv, settings, precision)['total']
        primary = precise.full(pu, pv, settings, precision)['total']
        values = [float(z) for v in (source, primary) for z in (v.real, v.imag)]
        if not all(math.isfinite(v) for v in values):
            raise ArithmeticError('Nonfinite sample value')
        return {'sample': index, 'contour': contour, 'dps_outer': precision,
                'source_decimal': [mp.nstr(source.real, 48), mp.nstr(source.imag, 48)],
                'primary_decimal': [mp.nstr(primary.real, 48), mp.nstr(primary.imag, 48)],
                'source': values[:2], 'primary': values[2:]}
    except Exception:
        return {'sample': index, 'failure': traceback.format_exc()}


def pilot(workers):
    if (OUT/'report.json').exists() or (OUT/'samples.npz').exists():
        raise FileExistsError('Pilot output already exists; preserve it')
    pre = json.loads((OUT/'preflight.json').read_text())
    if not pre['all_pass'] or pre['inputs'] != inputs():
        raise AssertionError('Preflight missing, failed or stale')
    initial = inputs(review=True)
    initial[str((OUT/'preflight.json').relative_to(ROOT))] = sha(OUT/'preflight.json')
    start = time.monotonic()
    streams = np.random.SeedSequence(2026102412).spawn(8)
    all_labels, all_x, stream_stats = [], [], []
    for i, stream in enumerate(streams):
        rng = np.random.Generator(np.random.PCG64(stream))
        state = rng.bit_generator.state
        sampler = Sampler(rng)
        labels, x = sampler.four(256)
        all_labels.append(labels)
        all_x.append(x)
        stream_stats.append({'stream': i, 'spawn_key': list(stream.spawn_key), 'initial': state,
                             'final': rng.bit_generator.state, 'sampler': sampler.stats})
    labels, x = np.concatenate(all_labels), np.concatenate(all_x)
    lu, lv, margins = source_logs(labels, x)
    pu, pv = primary_logs(x)
    np.savez_compressed(OUT/'samples.npz', labels=labels, x=x, LU=lu, LV=lv,
                        primary_LU=pu, primary_LV=pv, phase_margin=margins)
    dump(OUT/'sample-provenance.json', {'inputs': initial, 'seed_sequence': 2026102412,
         'streams': stream_stats, 'samples_sha256': sha(OUT/'samples.npz'), 'numpy': np.__version__})
    # Fork after building the read-only linear arrays, avoiding32 duplicate
    # spectral builds. All libraries are single-threaded before this point.
    conv.grid(**SETTINGS)
    conv.grid(**{**SETTINGS, 'contour': .30})
    jobs = [(i, complex(lu[i]), complex(lv[i]), complex(pu[i]), complex(pv[i]), .25, 50) for i in range(len(x))]
    rows = []
    with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context('fork')) as pool:
        for row in pool.map(evaluate, jobs, chunksize=4):
            rows.append(row)
            if len(rows) % 256 == 0:
                print(encode({'samples_evaluated': len(rows), 'total': len(jobs)}), flush=True)
        selected = [i for stream in range(8) for i in (256*stream, 256*stream+255)]
        follow = [(i, complex(lu[i]), complex(lv[i]), complex(pu[i]), complex(pv[i]), .30, 80) for i in selected]
        checks = list(pool.map(evaluate, follow, chunksize=1))
    dump(OUT/'values.json', rows)
    dump(OUT/'contour-checks.json', checks)
    failures = [r['sample'] for r in rows+checks if 'failure' in r]
    comparisons = []
    if not failures:
        for follow in checks:
            old = rows[follow['sample']]
            comparisons.append({'sample': follow['sample'],
                'source_difference': abs(complex(*old['source'])-complex(*follow['source'])),
                'primary_difference': abs(complex(*old['primary'])-complex(*follow['primary']))})
        source = np.asarray([complex(*r['source']) for r in rows])
        primary = np.asarray([complex(*r['primary']) for r in rows])
        delta = XL/2*(source-primary).real
        plain = XL/2*source.real
        controlled = Q1_PRIMARY+delta
        stats = mean_se(controlled)
        replicate_means = [float(np.mean(controlled[256*i:256*(i+1)])) for i in range(8)]
        summary = {'exploratory_Q1': stats, 'raw_source_estimator': mean_se(plain),
                   'replicate_means': replicate_means,
                   'replicate_mean_empirical_se': float(np.std(replicate_means, ddof=1)/math.sqrt(8)),
                   'variance_reduction': float(np.var(plain, ddof=1)/np.var(controlled, ddof=1)),
                   'G0_same_draws': mean_se(Q0_PRIMARY+XL/2*(free_value(lu, lv)-free_value(pu, pv)).real),
                   'max_absolute_source_F1': float(max(abs(source))),
                   'max_absolute_control_difference': float(max(abs(source-primary))),
                   'ideal_Hoeffding_half_width_delta_05': XL*4e9*math.sqrt(2*math.log(40)/len(x)),
                   'ideal_Hoeffding_samples_for_1e_minus3': math.ceil(2*(XL*4e9)**2*math.log(40)/1e-6)}
        np.savez_compressed(OUT/'statistics-inputs.npz', source=source, primary=primary,
                            controlled=controlled, raw=plain)
    else:
        summary = {'failed_samples': failures}
    gates = {'all_values_finite': not failures,
             'fixed_subset_contour_consistency': bool(comparisons) and max(max(r['source_difference'], r['primary_difference']) for r in comparisons) < 1e-8,
             'all_predeclared_samples_retained': len(rows) == 2048 and len(checks) == 16,
             'inputs_unchanged': all(sha(ROOT/p) == digest for p, digest in initial.items())}
    result = {'inputs': initial, 'settings': SETTINGS, 'T': T, 'L': L, 'workers': workers,
              'source_norm_numerically_divided': False, 'summary': summary,
              'subset_comparisons': comparisons, 'gates': gates, 'all_pass': all(gates.values()),
              'seconds': time.monotonic()-start,
              'artifacts': {p.name: sha(p) for p in OUT.iterdir() if p.is_file()},
              'scope': 'Exploratory normalized-source variance and resource pilot; empirical standard errors only',
              'finite_sample_precise_confidence_guarantee': False, 'floating_sampling_error_bounded': False,
              'total_source_accuracy_certified': False, 'finite_G_derivative_proven': False,
              'independent_bulk_entropy_complete': False, 'new_physics_established': False}
    dump(OUT/'report.json', result)
    print(encode({'gates': gates, 'all_pass': result['all_pass'], 'seconds': result['seconds'], 'summary': summary}))
    return 0 if result['all_pass'] else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preflight', action='store_true')
    parser.add_argument('--workers', type=int, default=32)
    args = parser.parse_args()
    if not 1 <= args.workers <= 32 or any(os.environ.get(k) != '1' for k in conv.THREADS):
        raise ValueError('Use1..32workers and all six scientific thread variables1')
    raise SystemExit(preflight() if args.preflight else pilot(args.workers))
