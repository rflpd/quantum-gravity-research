#!/usr/bin/env python3
"""Exact principal tensor controls; not a full graviton exchange calculation."""
import argparse
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-fold-trace-20261030/checks-v1.json'
INPUTS = ['docs/holographic_bulk_fold_trace_cancellation_candidate_20261030.md',
          'docs/holographic_bulk_actual_prepared_domain_review_20261025.md',
          'scripts/holographic_bulk_fold_trace_checks.py']


def report():
    v, w = s.Matrix(s.symbols('v0:3')), s.Matrix(s.symbols('w0:3'))
    q, p, eye = v*v.T, w*w.T, s.eye(3)
    pair = lambda a, b: s.expand(s.trace(a.T*b))
    reversal = lambda a: a-eye*s.trace(a)
    inverse = lambda a: a-eye*s.trace(a)/2
    gates = dict(
        three_dimensional_trace_inverse=all(s.simplify(t) == 0 for t in inverse(reversal(q))-q),
        rank_one_leading_self_pair_zero=pair(q, reversal(q)) == 0,
        distinct_direction_cross_formula=s.expand(pair(q, reversal(p))-(v.dot(w)**2-v.dot(v)*w.dot(w))) == 0,
        dropping_trace_negative_control=pair(s.diag(1, 0, 0), s.diag(1, 0, 0)) == 1,
        orthogonal_directions_not_cancelled=pair(s.diag(1, 0, 0), reversal(s.diag(0, 1, 0))) == -1)
    return dict(gates=gates, all_pass=all(gates.values()),
        input_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS},
        scope='Principal trace-reversed tensor algebra only. No complete operator, actual fold coefficient, overlapping images, regulator limit, physical state or entropy result.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = report()
    if args.verify:
        if json.loads(OUT.read_text()) != result:
            raise SystemExit('Frozen trace check differs from replay')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['all_pass'] else 1)
