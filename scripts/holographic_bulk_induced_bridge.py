"""Nonzero induced-metric bridge to the raw remainder, not full gravity."""
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-induced-bridge-v1/report.json'


def residual(ell,p,order=192):
    if ell<=0 or p<=0:
        raise ValueError('Positive heat length and momentum required')
    v = ell*p
    nodes,weights = leggauss(order)
    theta = (nodes+1)*np.pi/4
    cosine = np.cos(theta)
    weights = weights/2

    def integrand(u):
        r = np.sqrt((u-v/2)**2+u*v*(1+cosine))
        t = np.sqrt((u-v/2)**2+u*v*(1-cosine))
        Q = r+t
        d = u*v*cosine
        sinhc = np.ones_like(d)
        np.divide(np.sinh(d),d,out=sinhc,where=d!=0)
        value = -2*(u*u+v*v/4)*np.exp(-u*u-v*v/4)*(np.cosh(d)/Q-Q*sinhc/2)
        zero = np.exp(-u*u)*(2*u**3-u)
        return float(u*(np.dot(weights,value)-zero)/(2*np.pi*ell**3))

    edges = sorted(set([0.,v/2,v,.1,1.,3.,8.]))
    parts = [quad(integrand,a,b,epsabs=2e-10,epsrel=2e-9,limit=200)
             for a,b in zip(edges[:-1],edges[1:])]
    return float(sum(a for a,_ in parts)),float(sum(b for _,b in parts))


def radial_check(r,t,beta,wall):
    Q = r+t
    dn = quad(lambda s:np.exp(-(Q+beta)*s)*(2*r*t+beta/(wall+s)),
              0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]-Q
    raw = quad(lambda s:-beta*np.exp(-(Q+beta)*s)*(2*r*t/Q-1/(wall+s)),
               0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
    target = -(r*r+t*t)/Q
    return dict(r=r,t=t,beta=beta,wall=wall,dn=float(dn),raw=float(raw),
                target=float(target),error=float(abs(dn-raw-target)))


def make_report():
    rows = []
    target = 3/256
    for ell in (.2,.1,.05,.025,.0125):
        value,error = residual(ell,1.)
        low,_ = residual(ell,1.,128)
        rows.append(dict(ell=ell,value=value,quad_error=error,
                         relative_error=abs(value/target-1),refinement=abs(value-low)))
    scalings = []
    for p in (.5,2.):
        value,_ = residual(.05/p,p)
        scalings.append(dict(p=p,value=value,error=abs(value/(p**3*rows[2]['value'])-1)))
    radial = [radial_check(r,t,beta,wall) for r,t in ((.7,1.2),(1.3,2.1))
              for beta in (1.,2.,4.) for wall in (.04,.1)]
    gates = dict(radial_bridge=max(r['error'] for r in radial)<1e-10,
                 nonlocal_limit=rows[-1]['relative_error']<.03,
                 cutoff_improves=rows[-1]['relative_error']<rows[0]['relative_error'],
                 angular_refinement=max(r['refinement'] for r in rows)<2e-6,
                 cubic_scaling=max(r['error'] for r in scalings)<1e-8)
    paths = ['scripts/holographic_bulk_induced_bridge.py','tests/test_holographic_bulk_induced_bridge.py',
             'docs/holographic_bulk_induced_bridge_protocol_20261013.md']
    return dict(rows=rows,target=target,scalings=scalings,radial=radial,
                gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Heat DN minus raw-remainder induced response, not a complete gravitational comparison.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full induced bridge replay matches')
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
