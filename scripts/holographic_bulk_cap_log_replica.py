"""Copied-cap partial-log normalization identities and counterexamples."""
import argparse
import json

import sympy as s

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-log-replica-v1/report.json'


def checks():
    a,b,c = s.symbols('a b c',real=True)
    block = s.Matrix([[a,c],[c,b]])
    copies = all(s.simplify(s.trace(s.diag(*([block]*n))**2)-n*s.trace(block**2))==0 for n in (2,3,4))
    t,k = s.symbols('t k',positive=True)
    rho = s.Matrix([[s.Rational(2,3),s.Rational(1,10)],[s.Rational(1,10),s.Rational(1,3)]])
    unnormalized = s.exp(-k*t)*rho
    normalized = unnormalized/s.trace(unnormalized)
    scalar = all(s.simplify(v)==0 for v in normalized-rho)
    n,alpha = s.symbols('n alpha',real=True)
    local = n*k
    replica = s.simplify(s.diff(local,n).subs(n,1)-k)==0
    fake = n*k+alpha*s.sin(s.pi*(n-1))
    integer_equal = all(s.simplify(fake.subs(n,j)-j*k)==0 for j in (1,2,3,4))
    ambiguity = s.simplify(s.diff(fake,n).subs(n,1)-k-s.pi*alpha)==0
    # A non-scalar factor changes the probabilities even after normalization.
    weights = s.Matrix([s.Rational(2,3)*s.exp(-t),s.Rational(1,3)*s.exp(t)])
    probability = weights[0]/sum(weights)
    changed = s.simplify(s.diff(probability,t).subs(t,0)+s.Rational(4,9))==0
    return dict(block_copy_additivity=bool(copies),scalar_normalization=bool(scalar),
                local_replica_cancellation=bool(replica),integer_only_counterexample=bool(integer_equal and ambiguity),
                operator_factor_counterexample=bool(changed))


def make_report():
    gates = checks()
    paths = ['scripts/holographic_bulk_cap_log_replica.py',
             'tests/test_holographic_bulk_cap_log_replica.py',
             'docs/holographic_bulk_cap_log_replica_protocol_20261014.md',
             'scripts/holographic_bulk_heat_preparation.py',
             'data/derived/holographic-bulk-cap-log-continuous-v1/report.json']
    return dict(gates=gates,all_gates_pass=all(gates.values()),
                scope='Algebra for copied fixed-boundary source-only log; not full entropy.',
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full copied-cap log replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
