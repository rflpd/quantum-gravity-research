#!/usr/bin/env python3
"""Retain direct per-seed coverage and elementary convolution index controls."""
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
import os
from pathlib import Path
import time

import mpmath as mp
import numpy as np

import holographic_mixed_mellin_convolution as c
from holographic_mixed_precise_assembly import OUT, sha


def direct_raw(u, v, settings):
    g, A, B, C, lam = c.sequences(u, v, settings)
    rows, m = [], len(A)
    for begin in range(0, m, 32):
        end = min(begin+32, m)
        idx = np.arange(begin, end)[:, None]+np.arange(m)[None, :]
        values = (A[begin:end, None]*B[None, :]*C[idx]
                  *(c.CP*g['alpha'][begin:end, None]*g['alpha'][None, :]*g['spectral'][idx]-c.C0))
        rows.extend(complex(z) for z in np.sum(values, axis=1))
    return c.compensated(rows)


def one(row):
    start = time.monotonic()
    lu, lv = [complex(*z) for z in row['logs']]
    pairs = ((lu, lv), (lv, lu), (-lu, lv-lu))
    raw = [direct_raw(u, v, row['settings']) for u, v in pairs]
    fft_raw = [complex(*z) for z in row['raw_binary64_sums']]
    with mp.workdps(80):
        u, v, D = mp.mpc(lu), mp.mpc(lv), mp.mpf('1.5')
        h, contour = mp.mpf(row['settings']['step']), mp.mpf(row['settings']['contour'])
        exact_pairs = ((u, v), (v, u), (-u, v-u))
        prefactors = (mp.mpc(1), mp.exp(D*(u-v)), mp.exp(D*u))
        levels = {name: [] for name in ('raw', 'fixed_unweighted', 'pole_unweighted', 'seed_unweighted', 'channel')}
        reference_channels, fft_channels = [], []
        for a, b, (p, q), weight in zip(raw, fft_raw, exact_pairs, prefactors):
            multiplier = mp.exp(contour*(2*p-q))*h*h/(4*mp.pi**2)
            residue = mp.mpc(0) if q == 0 else 2*D*D*(q/mp.tanh(q/2)-2)
            x, y = multiplier*mp.mpc(a), multiplier*mp.mpc(b)
            reference_channels.append(weight*(x+residue))
            fft_channels.append(weight*(y+residue))
            for name, left, right in (('raw', mp.mpc(a), mp.mpc(b)),
                    ('fixed_unweighted', x, y), ('pole_unweighted', residue, residue),
                    ('seed_unweighted', x+residue, y+residue),
                    ('channel', reference_channels[-1], fft_channels[-1])):
                levels[name].append({'reference': [mp.nstr(left.real, 65), mp.nstr(left.imag, 65)],
                    'fft': [mp.nstr(right.real, 65), mp.nstr(right.imag, 65)],
                    'absolute_error': mp.nstr(abs(left-right), 60),
                    'normalized_error': mp.nstr(abs(left-right)/(1+abs(left)), 60)})
        ref, f = mp.fsum(reference_channels), mp.fsum(fft_channels)
        levels['total'] = [{'reference': [mp.nstr(ref.real, 65), mp.nstr(ref.imag, 65)],
                           'fft': [mp.nstr(f.real, 65), mp.nstr(f.imag, 65)],
                           'absolute_error': mp.nstr(abs(ref-f), 60),
                           'normalized_error': mp.nstr(abs(ref-f)/(1+abs(ref)), 60)}]
        maximum = max(mp.mpf(v['normalized_error']) for vals in levels.values() for v in vals)
        # Pole equality here is deliberately shared and is not an independent
        # residue check; that is supplied by residue-audit and precise assembly.
        return {'label': row['label'], 'levels': levels,
                'max_normalized_error': mp.nstr(maximum, 60),
                'pass': bool(maximum < mp.mpf('5e-11')), 'seconds': time.monotonic()-start,
                'pole_independence': 'Shared in this comparison; independently audited separately'}


def main():
    if any(os.environ.get(k) != '1' for k in c.THREADS):
        raise ValueError('Single scientific threads required')
    rows = json.loads((OUT/'large.json').read_text())
    chosen = [r for r in rows if r['label'] in ('tuple0-s0.3', 'synthetic-lu-phase')]
    if len(chosen) != 2:
        raise AssertionError('Required saved cases missing')
    impulses = []
    for i, j in ((0, 0), (0, 2), (2, 2)):
        a, b = np.zeros(3, complex), np.zeros(3, complex)
        a[i], b[j] = 1+2j, 3-1j
        expected = np.zeros(5, complex)
        expected[i+j] = a[i]*b[j]
        got = c.linear(a, b, 5)
        impulses.append({'positions': [i, j], 'max_error': float(max(abs(got-expected)))})
    wrong = c.ifft(c.fft(a, 3)*c.fft(b, 3))
    wrong_detected = abs(wrong[1]-(1+2j)*(3-1j)) < 1e-13 and abs(wrong[1]) > 1
    with ProcessPoolExecutor(max_workers=2, mp_context=multiprocessing.get_context('fork')) as pool:
        results = list(pool.map(one, chosen))
    gates = {'linear_impulse_locations': all(r['max_error'] < 1e-13 for r in impulses),
             'circular_wrap_detected': bool(wrong_detected),
             'all_component_levels': all(r['pass'] for r in results)}
    paths = [Path(__file__), OUT/'report.json', OUT/'large.json',
             c.ROOT/'docs/holographic_mixed_convolution_validation_protocol_20261024.md',
             c.ROOT/'scripts/holographic_mixed_precise_assembly.py',
             c.ROOT/'scripts/holographic_mixed_mellin_convolution.py']
    result = {'inputs': {str(p.relative_to(c.ROOT)): sha(p) for p in paths},
              'impulse_rows': impulses, 'rows': results, 'gates': gates, 'all_pass': all(gates.values()),
              'scope': 'Closes finite-case unweighted-seed coverage gap; shared kernel arithmetic remains unbounded'}
    c.dump(OUT/'validation.json', result)
    print(json.dumps({'gates': gates, 'all_pass': result['all_pass'],
                      'maximum_normalized_component_difference': max(float(r['max_normalized_error']) for r in results)}))
    return 0 if result['all_pass'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
