"""Full slice charge of the infrared-completion Lie tensor."""
import argparse
import json

import sympy as s

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-charge-transfer-v1/report.json'


def density(h,z,x):
    return h[0,0]+2*h[1,1]+z*s.diff(h[1,1],z)-z*s.diff(h[0,1],x)


def checks():
    z,x = s.symbols('z x',real=True,positive=True)
    v = s.Matrix([s.Function('a')(z,x),s.Function('b')(z,x)])
    coordinates = (z,x)
    g = s.eye(2)/z**2
    lie = s.Matrix(2,2,lambda a,b:sum(v[c]*s.diff(g[a,b],coordinates[c])+
                   g[c,b]*s.diff(v[c],coordinates[a])+
                   g[a,c]*s.diff(v[c],coordinates[b]) for c in range(2)))
    primitive = (s.diff(v[1],z)-s.diff(v[0],x))/z
    identity = s.simplify(density(lie,z,x)-s.diff(primitive,x))==0

    px,p = s.symbols('px p',real=True,positive=True)
    sig,eps = s.symbols('sig eps')
    f = s.Function('f')(z)
    F = s.Function('F')(p*z)
    vz = f*z*sig
    vx = f*(eps*F-z*z*s.I*px*sig/2)
    expected = (s.diff(f,z)*eps*F+f*eps*s.diff(F,z))/z-(z*s.diff(f,z)/2+2*f)*s.I*px*sig
    actual = (s.diff(vx,z)-s.I*px*vz)/z
    fourier = s.simplify(actual-expected)==0

    # A nondecaying primitive prevents the exhaustion cancellation.
    counter = lie.subs({v[0]:0,v[1]:z*z*s.tanh(x)/2}).doit()
    counter_density = s.simplify(density(counter,z,x))
    control = s.simplify(counter_density-1/s.cosh(x)**2)==0
    integral = s.integrate(1/s.cosh(x)**2,(x,-s.oo,s.oo))
    return dict(full_lie_identity=bool(identity),actual_cutoff_primitive=bool(fourier),
                charged_control_density=bool(control),charged_control_integral=bool(integral==2))


def make_report():
    gates = checks()
    paths = ['scripts/holographic_bulk_cap_charge_transfer.py',
             'tests/test_holographic_bulk_cap_charge_transfer.py',
             'docs/holographic_bulk_cap_charge_transfer_protocol_20261014.md',
             'scripts/holographic_bulk_inner_chart.py',
             'data/derived/holographic-bulk-cap-dirichlet-v1/report.json',
             'data/derived/holographic-bulk-cap-infrared-v1/report.json']
    return dict(gates=gates,all_gates_pass=all(gates.values()),
                charged_control_unscaled_integral=2,
                scope='Symbolic charge identity; analytic actual-source exhaustion documented separately.',
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full charge transfer replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
