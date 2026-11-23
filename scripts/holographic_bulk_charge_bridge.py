"""Zero-heat integrated Euclidean constraint versus Lorentzian energy."""
import argparse
import json

import numpy as np
from scipy.integrate import quad
import sympy as s

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_metric import source_grid
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-charge-bridge-v1/report.json'
ENERGY = ROOT/'data/derived/holographic-bulk-prepared-energy-v1/report.json'


def halfspace(w, a):
    # One cap, after the x and shifted Euclidean time integrations.
    b = w*w+a*a
    return -9*w*w/(64*b**2.5)+45*w**4/(256*b**3.5)


def direct_halfspace(w, a):
    # Integrate y first analytically, then x numerically, independently
    # of the Lorentzian density and its primitive.
    def integrand(x):
        b = x*x+w*w+a*a
        return -3*w*w/(8*np.pi*b**3)+9*w**4/(16*np.pi*b**4)
    return quad(integrand,-np.inf,np.inf,epsabs=1e-12,epsrel=1e-12)[0]


def symbolic_checks():
    z,x,e,a,v = s.symbols('z x e a v',positive=True)
    q = s.Function('q')(z,x)
    coords = (z,x)
    g = s.diag(1,1+e*q)/z**2
    inv = g.inv()
    gamma = [[[s.simplify(sum(inv[i,l]*(s.diff(g[l,k],coords[j])+
                s.diff(g[l,j],coords[k])-s.diff(g[j,k],coords[l]))/2
                for l in range(2))) for k in range(2)] for j in range(2)] for i in range(2)]
    ricci = s.zeros(2)
    for i in range(2):
        for j in range(2):
            ricci[i,j] = sum(s.diff(gamma[k][i][j],coords[k])-
                s.diff(gamma[k][i][k],coords[j])+sum(
                gamma[k][i][j]*gamma[l][k][l]-gamma[l][i][k]*gamma[k][j][l]
                for l in range(2)) for k in range(2))
    curvature = s.simplify(sum(inv[i,j]*ricci[i,j] for i in range(2) for j in range(2)))
    variation = s.simplify(s.diff(curvature,e).subs(e,0))
    D = x*x+z*z+v*v
    kernel = z**s.Rational(3,2)/(s.sqrt(2*s.pi)*D**s.Rational(3,2))
    stress = s.diff(kernel,z)*s.diff(kernel,v)
    tail = -3*z*z/(8*s.pi*D**3)+9*z**4/(16*s.pi*D**4)
    b = z*z+a*a
    euclidean = -9*z*z/(64*b**s.Rational(5,2))+45*z**4/(256*b**s.Rational(7,2))
    lorentzian = 9*z*(z*z-4*a*a)/(256*b**s.Rational(7,2))
    return dict(curvature=s.simplify(variation-z*s.diff(q,z)+z*z*s.diff(q,z,2))==0,
                euclidean_primitive=s.simplify(s.diff(tail,v)+stress)==0,
                analytic_charge=s.simplify(euclidean/z-lorentzian)==0)


def make_report():
    rows = []
    for a in (.3,.6,1.2):
        for w in (.02,.08):
            exact = halfspace(w,a)
            direct = direct_halfspace(w,a)
            rows.append(dict(a=a,wall=w,euclidean_halfspace=exact,
                             quadrature_relative_error=abs(direct-exact)/abs(exact)))
    _,eta,weights = source_grid(96,192)
    source = []
    frozen = json.loads(ENERGY.read_text())
    for row in frozen['source']:
        w = row['wall']
        integrated_slope = float(-32*np.pi*np.sqrt(2)*np.dot(weights,halfspace(w,np.abs(eta))))
        charge = integrated_slope/(16*np.pi*w)
        target = row['excised_energy']
        source.append(dict(wall=w,integrated_radial_slope=integrated_slope,
                           constraint_charge=charge,lorentzian_energy=target,
                           relative_difference=abs(charge-target)/abs(target)))
    gates = symbolic_checks()
    gates.update(quadrature=max(r['quadrature_relative_error'] for r in rows)<1e-9,
                 source_charge=max(r['relative_difference'] for r in source)<1e-10)
    paths = ['scripts/holographic_bulk_charge_bridge.py','scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_charge_bridge_protocol_20261013.md',
             'tests/test_holographic_bulk_charge_bridge.py',str(ENERGY.relative_to(ROOT))]
    return dict(rows=rows,source=source,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full charge-bridge replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
