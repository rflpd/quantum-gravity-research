"""Growing radial metric contribution versus the scalar graph residual."""
import argparse
import json

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

from holographic_bulk_induced_bridge_exact import exact
from holographic_bulk_nonuniform_uv import independent_plane
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-growing-bridge-v1/report.json'


def growing(ell,p,wall,order=144):
    v = ell*p
    nodes,weights = leggauss(order)
    cosine = np.cos((nodes+1)*np.pi/4)
    weights = weights/2
    def integrand(u):
        r = np.sqrt((u-v/2)**2+u*v*(1+cosine))
        t = np.sqrt((u-v/2)**2+u*v*(1-cosine))
        Q = r+t
        D = v*v*(1-4*u*u*cosine*cosine/(Q*Q))/2
        value = np.exp(-u*u-v*v/4)*(wall*D/ell**4-2*v*v*u*u*cosine*cosine/(ell**3*Q**3))
        return float(u*np.dot(weights,value)/(2*np.pi))
    edges = sorted(set([0.,v/2,v,.1,1.,3.,8.]))
    return float(sum(quad(integrand,a,b,epsabs=1e-11,epsrel=1e-10,limit=200)[0]
                     for a,b in zip(edges[:-1],edges[1:])))


def symbolic():
    r,t,w,D,C,E = sp.symbols('r t w D C E',positive=True)
    Q = r+t
    tau = 2*C*E*(1-w*Q/2+w*w*D)
    derivative = C*E*(-4*r*t*w/Q+2)
    c2 = (tau-derivative)/(2*w)
    target = C*E*(w*D-(r-t)**2/(2*Q))
    normalization = (16*sp.pi**2/sp.sqrt(2))/(8*sp.sqrt(2)*sp.pi**2)
    return bool(sp.simplify(c2-target)==0 and normalization==1)


def make_report():
    rows = []
    for ell in (.08,.16,.3):
        for p in (.5,1.,2.):
            value = growing(ell,p,.04)
            low = growing(ell,p,.04,96)
            product = 1/(4*np.sqrt(np.pi)*ell**3)+exact(ell,p)
            graph = float(np.sum(independent_plane(ell,p,wall=.04)))
            rows.append(dict(ell=ell,p=p,growing=value,product=float(product),graph=graph,
                             error=abs(product-value-graph),refinement=abs(value-low)))
    limits = []
    for ell in (.1,.05,.025,.0125):
        value = growing(ell,1.,0.)+1/(32*np.sqrt(np.pi)*ell)
        limits.append(dict(ell=ell,value=value,relative_error=abs(value/(3/256)-1)))
    gates = dict(initial_trace=symbolic(),full_graph_bridge=max(r['error'] for r in rows)<1e-8,
                 angular_refinement=max(r['refinement'] for r in rows)<1e-8,
                 nonlocal_growing=limits[-1]['relative_error']<.01,
                 cutoff_improves=limits[-1]['relative_error']<limits[0]['relative_error'])
    paths = ['scripts/holographic_bulk_growing_bridge.py','tests/test_holographic_bulk_growing_bridge.py',
             'docs/holographic_bulk_growing_bridge_protocol_20261013.md',
             'scripts/holographic_bulk_induced_bridge_exact.py','scripts/holographic_bulk_nonuniform_uv.py',
             'docs/holographic_bulk_heat_outer_argument_20261013.md']
    return dict(rows=rows,limits=limits,gates={k:bool(v) for k,v in gates.items()},
                all_gates_pass=bool(all(gates.values())),provenance={p:sha(ROOT/p) for p in paths},
                scope='Full radial metric derivative bridge, not physical global gauge/state selection.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full growing bridge replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')


if __name__ == '__main__':
    main()
