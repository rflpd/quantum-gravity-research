"""Full affine horizon integral for the explicit scalar lifting only."""
import argparse
import json

import numpy as np
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_heat_preparation import GAP, cap_filter
from holographic_bulk_metric import BALL, source_grid
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-horizon-v1/report.json'


def coefficients(y, ux, uy):
    x0,z0 = BALL*np.tanh(y),BALL/np.cosh(y)
    return ((BALL**2-2*x0*ux+ux*ux+uy*uy)/z0,
            (ux*ux+uy*uy-BALL**2-2j*BALL*uy)/z0)


class Horizon:
    def __init__(self,y,ell,source=24,order=24):
        bx,eta,self.sw = source_grid(source,2*source)
        by = -np.abs(eta)
        self.a0,self.b0 = coefficients(y,bx,by)
        nodes,weights = hermgauss(order)
        nx,ny = np.meshgrid(nodes,nodes,indexing='ij')
        ux = bx[:,None]+np.sqrt(2)*ell*nx.ravel()
        sy = by[:,None]+np.sqrt(2)*ell*ny.ravel()
        chi = cap_filter(sy)
        uy = np.where(chi>0,sy,-GAP)
        self.a,self.b = coefficients(y,ux,uy)
        self.weights = chi*np.outer(weights,weights).ravel()/np.pi

    def jet(self,p):
        D = self.a+self.b*p
        K = D**(-1.5)/np.sqrt(2*np.pi)
        ratio = self.b/D
        L = np.sum(self.weights*K,axis=1)
        Lp = np.sum(self.weights*(-1.5*ratio*K),axis=1)
        Lpp = np.sum(self.weights*(3.75*ratio*ratio*K),axis=1)
        D0 = self.a0+self.b0*p
        K0 = D0**(-1.5)/np.sqrt(2*np.pi)
        Kp = -1.5*self.b0/D0*K0
        Kpp = 3.75*(self.b0/D0)**2*K0
        terms = ((L-K0)*(L+K0),2*(L*Lp-K0*Kp),
                 2*(Lp*Lp+L*Lpp-Kp*Kp-K0*Kpp))
        return [float(2*np.pi*np.sqrt(2)*np.dot(self.sw,np.real(v))) for v in terms]

    def integral(self,order):
        nodes,weights = leggauss(order)
        v,w = (nodes+1)/2,weights/2
        return float(sum(-2*self.jet(p)[2]*ww/(1-vv)**2
                         for p,vv,ww in zip(v/(1-v),v,w)))


def make_report():
    rows = []
    for y in (0.,.5):
        calc = Horizon(y,.02)
        endpoint = 2*calc.jet(0.)[1]
        integral = calc.integral(48)
        coarse = calc.integral(32)
        source = 2*Horizon(y,.02,source=32).jet(0.)[1]
        heat = 2*Horizon(y,.02,order=32).jet(0.)[1]
        rows.append(dict(Y=y,endpoint=endpoint,integral=integral,
                         relative_error=abs(integral-endpoint)/abs(endpoint),
                         quadrature_refinement=abs(integral-coarse)/abs(endpoint),
                         source_refinement=abs(source-endpoint)/abs(endpoint),
                         heat_refinement=abs(heat-endpoint)/abs(endpoint),
                         tails=[2*calc.jet(p)[1] for p in (8.,16.)],
                         endpoints=[2*Horizon(y,e).jet(0.)[1] for e in (.04,.02,.01)]))
    gates = dict(horizon_identity=all(r['relative_error']<1e-4 for r in rows),
                 refinement=all(max(r[k] for k in ('quadrature_refinement','source_refinement','heat_refinement'))<1e-4 for r in rows),
                 tail=all(abs(r['tails'][1])<abs(r['tails'][0]) for r in rows),
                 cutoff_limit=all(abs(r['endpoints'][-1])<abs(r['endpoints'][0]) for r in rows))
    paths = ['scripts/holographic_bulk_cap_horizon.py','scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_metric.py','docs/holographic_bulk_cap_horizon_protocol_20261013.md',
             'tests/test_holographic_bulk_cap_horizon.py']
    return dict(rows=rows,gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full scalar horizon replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
