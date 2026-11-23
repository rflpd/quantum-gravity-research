#!/usr/bin/env python3
"""Independent quarter-contour and normalization checks of saved budgets."""
import hashlib
import json
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-mellin-budget-v1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def relative(a, b):
    return abs(a-b)/max(abs(a), abs(b), mp.mpf('1e-200'))


def main():
    report = json.loads((OUT/'report.json').read_text())
    combined = json.loads((OUT/'combined.json').read_text())
    unchanged = all(sha(ROOT/p) == digest for data in (report, combined)
                    for p, digest in data['inputs'].items())
    with mp.workdps(90):
        alpha, T, D = mp.pi/4, mp.mpf(1), mp.mpf('1.5')
        radius = mp.sin(alpha)/mp.sinh(T)
        beta = mp.atan(radius)
        gamma = mp.atan(mp.coth(T))
        delta, epsilon = mp.pi/2-gamma-beta, gamma-beta
        eta = 4*delta+2*epsilon
        g = mp.sin(eta/4)
        K = (24/g**5+36/g**3)/mp.pi
        k_error = relative(K, mp.mpf(report['support']['K_at_c_quarter']['decimal']))
        dplus = 2*(1+2*radius**2+mp.cos(2*delta))
        gA, gB = 4*mp.cos(beta)**2, 4*mp.sin(delta)**2
        # Direct positive monomials, independent of the implementation's
        # ur/vr substitution and exp(log(...)) spatial function.
        E1 = dplus/mp.sqrt(gA*gB)
        E2 = dplus**mp.mpf('2.5')/(mp.sqrt(gA)*gB**2)
        E3 = dplus**mp.mpf('2.5')/(gA**2*mp.sqrt(gB))
        pole_errors = []
        sum_errors = []
        for row in combined['rows']:
            exact_pole = (27/(64*(row['count']-1)**4*g**5)*(E1+E2+E3)
                          *mp.tanh(mp.pi*row['L'])/2)
            pole_errors.append(relative(exact_pole, mp.mpf(row['partial_errors']['pole']['decimal'])))
            total = mp.fsum(mp.mpf(row['partial_errors'][k]['decimal'])
                            for k in ('pole', 'mesh', 'window', 'modular_tail'))
            sum_errors.append(relative(total, mp.mpf(row['partial_errors']['sum']['decimal'])))
        mass_errors = []
        for L in (1, 2, 3, 4):
            numeric = mp.quad(lambda s: mp.pi/(2*mp.cosh(mp.pi*s)**2), [-L, 0, L])
            mass_errors.append(relative(numeric, mp.tanh(mp.pi*L)))
        metrics = {'quarter_contour_K_relative_error': k_error,
                   'all_source_poles_max_relative_error': max(pole_errors),
                   'component_sums_max_relative_error': max(sum_errors),
                   'modular_mass_max_relative_error': max(mass_errors)}
        gates = {k: bool(v < mp.mpf('1e-50')) for k, v in metrics.items()}
        gates['all_input_hashes'] = unchanged
        receipt = {'inputs': {str(p.relative_to(ROOT)): sha(p) for p in
                              (Path(__file__), OUT/'report.json', OUT/'combined.json')},
                   'metrics': {k: mp.nstr(v, 60) for k, v in metrics.items()},
                   'gates': gates, 'all_pass': all(gates.values()),
                   'rows_checked': len(combined['rows']),
                   'scope': 'Independent analytic simplifications and normalization replay, not interval certification'}
    with (OUT/'replay.json').open('x') as stream:
        json.dump(receipt, stream, indent=2)
        stream.write('\n')
    print(json.dumps(receipt))
    return 0 if receipt['all_pass'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
