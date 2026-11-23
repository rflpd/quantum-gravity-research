#!/usr/bin/env python3
"""Check the shared explicit residues at fixed saved complex log inputs."""
import cmath
import hashlib
import json
import math
from pathlib import Path

import mpmath as mp
from holographic_mixed_complex_exchange import pole

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-mellin-convolution-v1'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def high(lu, lv, precision):
    with mp.workdps(precision):
        u, v, D = mp.mpc(lu), mp.mpc(lv), mp.mpf('1.5')
        def P(x):
            return mp.mpc(0) if x == 0 else 2*D**2*(x/mp.tanh(x/2)-2)
        terms = [P(v), mp.exp(D*(u-v))*P(u), mp.exp(D*u)*P(v-u)]
        return terms+[mp.fsum(terms)]


def main():
    rows = []
    for source in json.loads((OUT/'large.json').read_text()):
        old = source['result']
        lu, lv = [complex(*v) for v in old['logs']]
        terms = [pole(lv), cmath.exp(1.5*(lu-lv))*pole(lu), cmath.exp(1.5*lu)*pole(lv-lu)]
        terms += [complex(math.fsum(z.real for z in terms), math.fsum(z.imag for z in terms))]
        a, b = high(lu, lv, 60), high(lu, lv, 90)
        with mp.workdps(90):
            precision_error = max(abs(x-y)/(1+abs(y)) for x, y in zip(a, b))
            errors = [abs(mp.mpc(x)-y) for x, y in zip(terms, b)]
            rows.append({'label': old['label'], 'logs': old['logs'],
                'binary64_components_then_sum': [[z.real, z.imag] for z in terms],
                'reference90_components_then_sum': [[mp.nstr(z.real, 70), mp.nstr(z.imag, 70)] for z in b],
                'absolute_errors_components_then_sum': [mp.nstr(e, 60) for e in errors],
                'normalized_errors_components_then_sum': [mp.nstr(e/(1+abs(z)), 60) for e, z in zip(errors, b)],
                'max_precision_normalized_change': mp.nstr(precision_error, 60),
                'precision_pass': bool(precision_error < mp.mpf('1e-40')),
                'component_above_1e_minus8': any(e > mp.mpf('1e-8') for e in errors)})
    inputs = [Path(__file__), OUT/'large.json', OUT/'report.json',
              ROOT/'docs/holographic_mixed_convolution_residue_protocol_20261024.md',
              ROOT/'scripts/holographic_mixed_complex_exchange.py']
    result = {'inputs': {str(p.relative_to(ROOT)): sha(p) for p in inputs}, 'rows': rows,
              'precision_all_pass': all(r['precision_pass'] for r in rows),
              'flagged_cases': [r['label'] for r in rows if r['component_above_1e_minus8']],
              'scope': 'Explicit residue and crossing-prefactor discrepancies only; not full F1 error',
              'outward_interval_certified': False, 'new_F1_quadrature': False}
    with (OUT/'residue-audit.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'precision_all_pass': result['precision_all_pass'],
                      'flagged_cases': result['flagged_cases'],
                      'max_absolute_discrepancy': max(float(e) for r in rows for e in r['absolute_errors_components_then_sum'])}))
    return 0 if result['precision_all_pass'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
