"""Boundary-lift and inner-face negative controls for charge selection."""
import argparse
import json

import sympy as s

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-charge-lift-v1/report.json'


def envelope_checks():
    X,b,k,c,d,v,r,l,lam = s.symbols('X b k c d v r l lam',real=True,nonzero=True)
    q = X+l*b
    I0 = k*q*q/2+c*q*b+d*b*b/2
    V = v*q+r*b
    stationary = -c*b/k-l*b-lam*v/k
    total = s.diff(I0+lam*V,b).subs(X,stationary)
    first_total = s.simplify(s.diff(total,lam).subs(lam,0))
    R = s.simplify(s.diff(I0,b,X)*(-v/k))
    physical = -c*v/k
    explicit = s.diff(V,b)
    return (dict(envelope=s.simplify(R+v*(c/k+l))==0,
                total_invariant=s.simplify(first_total-(r-c*v/k))==0,
                explicit_split=s.simplify(R+explicit-first_total)==0,
                lift_compensation=s.simplify(R+l*v-physical)==0,
                zero_envelope_not_zero_charge=s.simplify(R.subs(l,-c/k))==0 and physical!=0),
           dict(k=2,c=3,v=5,lift=-1.5,envelope_component=0.,physical_component=-7.5,
                covariance_zero_choice_r=7.5,total_with_that_r=0.))


def einstein_checks():
    z,t,x = coords = s.symbols('z t x',real=True,positive=True)
    e,B = s.symbols('e B',real=True)
    g = s.diag(1,-1+e*B*z*z,1+e*B*z*z)/z**2
    inv = g.inv()
    gamma = [[[s.simplify(sum(inv[a,l]*(s.diff(g[l,c],coords[b])+
                s.diff(g[l,b],coords[c])-s.diff(g[b,c],coords[l]))/2
                for l in range(3))) for c in range(3)] for b in range(3)] for a in range(3)]
    residuals = []
    for a in range(3):
        for b in range(3):
            ric = sum(s.diff(gamma[k][a][b],coords[k])-s.diff(gamma[k][a][k],coords[b])+
                sum(gamma[k][a][b]*gamma[l][k][l]-gamma[l][a][k]*gamma[k][b][l]
                    for l in range(3)) for k in range(3))
            residuals.append(s.simplify(s.diff(ric+2*g[a,b],e).subs(e,0)))
    G,Z,w = s.symbols('G Z w',positive=True)
    Q = s.diff(B*z*z,z)/(16*s.pi*G*z)
    return dict(homogeneous_einstein=all(v==0 for v in residuals),
                equal_nonzero_faces=s.simplify(Q.subs(z,w)-Q.subs(z,Z))==0 and
                                    s.simplify(Q-B/(8*s.pi*G))==0)


def cutoff_checks():
    z,x,y = coords = s.symbols('z x y',positive=True)
    chi,v = s.Function('chi')(z),s.Function('v')(y)
    g = s.eye(3)/z**2
    xi = [0,0,chi*v]
    lie = s.Matrix(3,3,lambda a,b:sum(xi[c]*s.diff(g[a,b],coords[c])+
                    g[c,b]*s.diff(xi[c],coords[a])+g[a,c]*s.diff(xi[c],coords[b])
                    for c in range(3)))
    return dict(lapse=s.simplify(lie[2,2]-2*chi*s.diff(v,y)/z**2)==0,
                mixed_face=s.simplify(lie[0,2]-s.diff(chi,z)*v/z**2)==0,
                no_radial_diagonal=lie[0,0]==0)


def make_report():
    gates,example = envelope_checks()
    gates.update(einstein_checks())
    gates.update(cutoff_checks())
    paths = ['scripts/holographic_bulk_charge_lift.py','tests/test_holographic_bulk_charge_lift.py',
             'docs/holographic_bulk_charge_lift_protocol_20261014.md']
    return dict(gates=gates,example=example,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Negative controls against a premature charge inference; no actual state or entropy selected.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full charge-lift replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
