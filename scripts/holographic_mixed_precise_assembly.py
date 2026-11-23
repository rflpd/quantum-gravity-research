#!/usr/bin/env python3
"""Higher-precision outer assembly around a binary64 convolution kernel."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import time

import mpmath as mp

import holographic_mixed_mellin_convolution as conv

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-precise-assembly-v1'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def encode(z):
    return [mp.nstr(z.real, 75), mp.nstr(z.imag, 75)]


def raw_sum(u, v, settings):
    g, A, B, C, lam = conv.sequences(u, v, settings)
    size = conv.next_fast_len(len(C))
    V = conv.linear(g['alpha']*A, g['alpha']*B, size)
    W = conv.linear(A, B, size)
    return conv.compensated(C*(conv.CP*g['spectral']*V-conv.C0*W))


def full(lu, lv, settings, dps=50):
    if not isinstance(dps, int) or dps < 40:
        raise ValueError('Assembly requires at least40digits')
    # These are exactly the frozen binary64 kernel's channel conventions.
    pairs = ((lu, lv), (lv, lu), (-lu, lv-lu))
    raw = [raw_sum(u, v, settings) for u, v in pairs]
    with mp.workdps(dps):
        u, v, D = mp.mpc(lu), mp.mpc(lv), mp.mpf('1.5')
        c, h = mp.mpf(settings['contour']), mp.mpf(settings['step'])
        exact_pairs = ((u, v), (v, u), (-u, v-u))
        crossing = (mp.mpc(1), mp.exp(D*(u-v)), mp.exp(D*u))
        def P(L):
            return mp.mpc(0) if L == 0 else 2*D**2*(L/mp.tanh(L/2)-2)
        fixed, residues, values = [], [], []
        for r, (a, b), factor in zip(raw, exact_pairs, crossing):
            f = factor*mp.exp(c*(2*a-b))*h*h/(4*mp.pi**2)*mp.mpc(r)
            p = factor*P(b)
            fixed.append(f)
            residues.append(p)
            values.append(f+p)
        return {'channels': values, 'total': mp.fsum(values),
                'fixed_channels': fixed, 'residue_channels': residues, 'raw_sums': raw}


def one_small(source):
    old = source['result']
    lu, lv = map(lambda z: complex(*z), old['logs'])
    result = full(lu, lv, old['settings'], 80)
    with mp.workdps(80):
        targets = [mp.mpc(*z) for z in old['reference80']]
        error = max(abs(a-b)/(1+abs(b)) for a, b in zip(result['channels'], targets))
        return {'logs': old['logs'], 'settings': old['settings'],
                'channels80': [encode(z) for z in result['channels']],
                'max_normalized_error': mp.nstr(error, 60), 'pass': bool(error < mp.mpf('5e-12'))}


def one_large(job):
    old, audit = job
    lu, lv = map(lambda z: complex(*z), old['logs'])
    start = time.monotonic()
    lower, higher = full(lu, lv, old['settings'], 50), full(lu, lv, old['settings'], 80)
    with mp.workdps(90):
        precision_error = max(abs(a-b)/(1+abs(b)) for a, b in zip(lower['channels'], higher['channels']))
        ref_poles = [mp.mpc(*z) for z in audit['reference90_components_then_sum'][:3]]
        residue_error = max(abs(a-b) for a, b in zip(higher['residue_channels'], ref_poles))
        old_channels = [mp.mpc(complex(*z)) for z in old['channels']]
        shifts = [abs(a-b) for a, b in zip(higher['channels'], old_channels)]
        raw_repeat = lower['raw_sums'] == higher['raw_sums']
        return {'label': old['label'], 'logs': old['logs'], 'settings': old['settings'],
                'channels80': [encode(z) for z in higher['channels']], 'total80': encode(higher['total']),
                'fixed_channels80': [encode(z) for z in higher['fixed_channels']],
                'residue_channels80': [encode(z) for z in higher['residue_channels']],
                'raw_binary64_sums': [conv.pair(z) for z in higher['raw_sums']],
                'assembly_precision_normalized_change': mp.nstr(precision_error, 60),
                'explicit_residue_max_absolute_error': mp.nstr(residue_error, 60),
                'old_new_channel_absolute_changes': [mp.nstr(z, 60) for z in shifts],
                'pass': bool(precision_error < mp.mpf('1e-40') and residue_error < mp.mpf('1e-30') and raw_repeat),
                'raw_sum_repeat_equal': raw_repeat, 'seconds': time.monotonic()-start}


def main():
    if any(os.environ.get(k) != '1' for k in conv.THREADS):
        raise ValueError('Use single-thread scientific libraries')
    OUT.mkdir(parents=True, exist_ok=False)
    original = conv.OUT
    source_report = json.loads((original/'report.json').read_text())
    if not source_report['all_pass']:
        raise AssertionError('Original finite-case qualification failed')
    for path, digest in source_report['inputs'].items():
        if sha(ROOT/path) != digest:
            raise AssertionError('Frozen input changed: '+path)
    paths = [Path(__file__), ROOT/'docs/holographic_mixed_precise_assembly_protocol_20261024.md',
             original/'report.json', original/'small.json', original/'large.json', original/'residue-audit.json']
    initial = {str(p.relative_to(ROOT)): sha(p) for p in paths}
    conv.dump(OUT/'launch.json', {'inputs': initial})
    small_jobs = json.loads((original/'small.json').read_text())
    large_rows = [r['result'] for r in json.loads((original/'large.json').read_text())]
    audits = json.loads((original/'residue-audit.json').read_text())['rows']
    large_jobs = [(r, next(a for a in audits if a['label'] == r['label'])) for r in large_rows]
    start = time.monotonic()
    with ProcessPoolExecutor(max_workers=10, mp_context=multiprocessing.get_context('fork')) as pool:
        small = list(pool.map(one_small, small_jobs))
    conv.dump(OUT/'small.json', small)
    if not all(r['pass'] for r in small):
        raise AssertionError('Small-grid assembly comparison failed; retained')
    with ProcessPoolExecutor(max_workers=8, mp_context=multiprocessing.get_context('fork')) as pool:
        large = list(pool.map(one_large, large_jobs))
    conv.dump(OUT/'large.json', large)
    gates = {'small_independent_reference': all(r['pass'] for r in small),
             'large_precision_and_residue_checks': all(r['pass'] for r in large),
             'inputs_unchanged': initial == {str(p.relative_to(ROOT)): sha(p) for p in paths}}
    report = {'inputs': initial, 'gates': gates, 'all_pass': all(gates.values()),
              'workers': {'small': 10, 'large': 8}, 'seconds': time.monotonic()-start,
              'artifacts': {p.name: sha(p) for p in OUT.iterdir() if p.is_file()},
              'scope': 'High-precision outer assembly around the existing binary64 FFT kernel',
              'FFT_Gamma_phase_input_errors_bounded': False, 'uniform_absolute_error_certified': False,
              'source_integral_computed': False, 'bulk_reconstruction_complete': False}
    conv.dump(OUT/'report.json', report)
    print(json.dumps({'gates': gates, 'all_pass': report['all_pass'], 'seconds': report['seconds'],
                     'max_residue_error': max(float(r['explicit_residue_max_absolute_error']) for r in large),
                     'max_channel_change': max(float(z) for r in large for z in r['old_new_channel_absolute_changes'])}))
    return 0 if report['all_pass'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
