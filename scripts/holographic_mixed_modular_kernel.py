#!/usr/bin/env python3
"""Supplemental finite modular-contour identity and nonzero mode-tail audit."""
import argparse
import hashlib
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
PARENT = ROOT/'data/derived/holographic-mixed-preparation-v1'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def inputs():
    paths = [Path(__file__).resolve(), ROOT/'docs/holographic_mixed_modular_kernel_20261024.md',
             PARENT/'report.json', PARENT/'replay.json']
    return {str(p.relative_to(ROOT)): sha(p) for p in paths}


def relative(a, b):
    return float(abs(a-b)/max(1., abs(a), abs(b)))


def case(q, n, a):
    p = q**np.arange(n)
    p /= p.sum()
    ad = np.diag(np.sqrt(np.arange(1, n)), -1)
    O = ad+ad.T
    b = 1-a
    def power(t):
        return np.diag(p.astype(complex)**t)
    R = power(1-b) @ O @ power(b-a) @ O @ power(a)
    Z = float(np.trace(R).real)
    M = power(-.5) @ R @ power(-.5)
    half = power(.5)
    trace_checks = []
    for s in (0., .2, .7):
        Ms = power(1j*s) @ M @ power(-1j*s)
        Os = power(1j*s) @ O @ power(-1j*s)
        direct = np.trace(half @ Ms @ half @ M)
        four = np.trace(power(a+.5-b) @ Os @ power(b-a) @ Os
                        @ power(a+.5-b) @ O @ power(b-a) @ O)
        trace_checks.append({'s': s, 'sandwiched': [direct.real, direct.imag],
                             'four_insertions': [four.real, four.imag],
                             'scaled_error': relative(direct, four)})
    delta = np.log(p[:, None])-np.log(p[None, :])
    coefficients = np.sqrt(p[:, None]*p[None, :])*abs(M)**2
    def integrand(s):
        trace = np.sum(coefficients*np.exp(1j*s*delta))
        return float(trace.real)*math.pi/(2*math.cosh(math.pi*s)**2)
    integral, err = quad(integrand, -12., 12., epsabs=1e-11, epsrel=1e-11, limit=300)
    d = R/Z-np.diag(p)
    terms = []
    for i in range(n):
        for j in range(n):
            w = 1/p[i] if i == j else (math.log(p[i])-math.log(p[j]))/(p[i]-p[j])
            terms.append(abs(d[i, j])**2*w)
    H = math.fsum(terms)
    computed_H = integral/Z**2-1
    return {'q': q, 'n': n, 'a': a, 'b': b, 'interpair_power': 2*a-.5,
            'Z': Z, 'trace_checks': trace_checks, 'H_spectral': H,
            'H_modular_integral': computed_H, 'metric_scaled_error': relative(H, computed_H),
            'quad_error_estimate_for_H': err/Z**2,
            'finite_matrix_omitted_tail_bound_for_H':
                2*math.exp(-24*math.pi)*float(np.sum(coefficients))/Z**2}


def main(out):
    out.mkdir(parents=True, exist_ok=False)
    before = inputs()
    rows = [case(q, n, a) for q in (.4, .7) for n in (8, 12) for a in (.15, .30)]
    mp.mp.dps = 80
    tails = []
    parent = json.loads((PARENT/'report.json').read_text())
    for row in parent['mode_rows']:
        T, N = mp.mpf(str(row['T'])), row['mode_endpoint']
        x = mp.exp(-4*T)
        tail = 4*x**(N+1)*((N+2)-(N+1)*x)/(1-x)**2
        tails.append({'T': row['T'], 'time_order': row['time_order'], 'N': N,
                      'original_binary64_bound': row['mode_tail_bound'],
                      'tail_bound_decimal': mp.nstr(tail, 60),
                      'log_bound_decimal': mp.nstr(mp.log(tail), 60),
                      'strictly_positive': bool(tail > 0),
                      'finest_less_than_1e_minus40': bool(tail < mp.mpf('1e-40')) if N == 64 else None})
    after = inputs()
    gates = {'four_insertion_trace_identity': max(x['scaled_error'] for r in rows for x in r['trace_checks']) < 1e-11,
             'integrated_modular_hessian': max(r['metric_scaled_error'] for r in rows) < 1e-9,
             'nonzero_tail_representations': all(r['strictly_positive'] for r in tails),
             'high_precision_finest_tail_threshold': all(r['finest_less_than_1e_minus40'] for r in tails if r['N'] == 64),
             'inputs_unchanged': before == after}
    report = {'schema': 'holographic-mixed-modular-kernel-v1', 'inputs_before': before,
              'inputs_after': after, 'finite_rows': rows, 'mode_tail_audit': tails,
              'grid': {'q': [.4, .7], 'n': [8, 12], 'a': [.15, .30], 'cases': 8},
              'gates': gates, 'all_gates_pass': all(gates.values())}
    path = out/'report.json'
    path.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'report': str(path), 'sha256': sha(path), 'gates': gates}, indent=2))
    return 0 if report['all_gates_pass'] else 2


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, default=ROOT/'data/derived/holographic-mixed-modular-kernel-v1')
    raise SystemExit(main(p.parse_args().out))
