"""Gauge-general inner flux and a sufficient inverted-chart decay bound."""
import argparse
import json

import numpy as np
from scipy.integrate import quad
import sympy as s

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-inner-chart-v1/report.json'


def current_checks():
    z,x = coords = s.symbols('z x',positive=True)
    g = s.eye(2)/z**2
    gi = g.inv()
    a,b,c = [s.Function(n)(z,x) for n in ('a','b','c')]
    h = s.Matrix([[a,b],[b,c]])
    hu = gi*h*gi
    trace = s.trace(gi*h)
    gamma = [[[sum(gi[i,l]*(s.diff(g[l,k],coords[j])+s.diff(g[l,j],coords[k])-
                    s.diff(g[j,k],coords[l]))/2 for l in range(2))
               for k in range(2)] for j in range(2)] for i in range(2)]
    dh = [s.simplify(sum(s.diff(hu[i,j],coords[j])+sum(
                gamma[i][j][k]*hu[k,j]+gamma[j][j][k]*hu[i,k] for k in range(2))
                for j in range(2))) for i in range(2)]
    N = 1/z
    vector = [s.simplify(N*(dh[i]-sum(gi[i,j]*s.diff(trace,coords[j]) for j in range(2)))-
                sum(hu[i,j]*s.diff(N,coords[j]) for j in range(2))+
                trace*sum(gi[i,j]*s.diff(N,coords[j]) for j in range(2))) for i in range(2)]
    divergence = z*z*sum(s.diff(vector[i]/z**2,coords[i]) for i in range(2))
    dR = (z*z*sum(s.diff(dh[i]/z**2,coords[i]) for i in range(2))-
          z*z*sum(s.diff(trace,v,2) for v in coords)+trace)
    expected = a+2*c+z*s.diff(c,z)-z*s.diff(b,x)
    return dict(hamiltonian_green=s.simplify(divergence-N*dR)==0,
                nongauge_flux=s.simplify(-vector[0]/z**2-expected)==0,
                radial_gauge=s.simplify(expected.subs({a:0,b:0}).doit()-s.diff(z*z*c,z)/z)==0)


def inversion_data():
    z,x = s.symbols('z x',positive=True)
    R = z*z+x*x
    U,V = z/R,x/R
    jac = s.Matrix([U,V]).jacobian([z,x])
    checks = dict(isometry=all(s.simplify(v)==0 for v in jac.T*jac/U**2-s.eye(2)/z**2),
                  shrinking_chart=s.simplify(U*U+V*V-1/R)==0)
    densities = []
    for H in (s.Integer(1),U):
        h = H*jac[1,:].T*jac[1,:]
        densities.append(s.factor(h[0,0]+2*h[1,1]+z*s.diff(h[1,1],z)-z*s.diff(h[0,1],x)))
    checks['constant_integral'] = s.integrate(densities[0],(x,0,s.oo))*2==0
    scale = s.symbols('scale',positive=True)
    checks['linear_homogeneity'] = s.simplify(densities[1].subs({z:scale*z,x:scale*x},simultaneous=True)-densities[1]/scale**5)==0
    u,v,B = s.symbols('u v B',positive=True)
    oldx = v/(u*u+v*v)
    inverted_hvv = B*s.diff(oldx,v)**2
    checks['mass_boundary_pole'] = s.simplify(s.limit(inverted_hvv,u,0)-B/v**4)==0
    return checks,[s.lambdify((z,x),f,'numpy') for f in densities]


def make_report():
    gates = current_checks()
    inversion,functions = inversion_data()
    gates.update(inversion)
    rows = []
    for z in (2.,4.,8.):
        constant = 2*quad(lambda x:functions[0](z,x),0,np.inf,epsabs=1e-13)[0]/(16*np.pi)
        linear = 2*quad(lambda x:functions[1](z,x),0,np.inf,epsabs=1e-13)[0]/(16*np.pi)
        bound = (27*np.pi*2/(2*z**3)+16/(3*z**4))/(16*np.pi)
        rows.append(dict(z=z,constant_charge=constant,linear_charge=linear,
                         rescaled_linear=linear*z**4,bound=bound))
    gates.update(constant_quadrature=max(abs(r['constant_charge']) for r in rows)<1e-11,
                 numerical_scaling=max(abs(r['rescaled_linear']/rows[0]['rescaled_linear']-1) for r in rows)<1e-9,
                 sufficient_bound=all(abs(r['linear_charge']+r['constant_charge'])<r['bound'] for r in rows))
    paths = ['scripts/holographic_bulk_inner_chart.py','tests/test_holographic_bulk_inner_chart.py',
             'docs/holographic_bulk_inner_chart_protocol_20261014.md']
    return dict(gates={k:bool(v) for k,v in gates.items()},rows=rows,all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Sufficient regularity criterion for inner flux; no verification that the actual prepared metric satisfies it.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full inner-chart replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
