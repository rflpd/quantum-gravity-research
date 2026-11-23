"""Stable cap Fourier weights and constrained tensor loop integration."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import erfcx

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_bulk_cap_radial import C,weight
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-loop-v1/report.json'


class CapWeight:
    def __init__(self,P,ell,source=24,order=96):
        self.P,self.ell = np.asarray(P),ell
        bx,eta,sw = source_grid(source,2*source)
        self.by = -np.abs(eta)
        self.a = (-GAP-self.by)/ell
        self.source = sw*np.exp(-1j*self.P[0]*bx)
        nodes,weights = leggauss(order)
        self.uy = -GAP+(nodes+1)*GAP/4
        self.wy = weights*GAP/4*cap_filter(self.uy)
        self.density = np.exp(-(self.uy[:,None]-self.by)**2/(2*ell**2))/(np.sqrt(2*np.pi)*ell)

    def temporal(self,ky):
        ky = np.asarray(ky)[:,None]
        full = np.exp(-1j*ky*self.by-.5*(self.ell*ky)**2)
        tail = .5*np.exp(-self.a**2/2+1j*ky*GAP)*erfcx((self.a+1j*self.ell*ky)/np.sqrt(2))
        transition = (np.exp(-1j*ky*self.uy)*self.wy)@self.density
        return full-tail+transition

    def values(self,u):
        p = np.linalg.norm(self.P)
        e = self.P/p
        v = u[:,0,None]*e+u[:,1,None]*np.array([-e[1],e[0]])
        result = np.empty(len(u),dtype=complex)
        for start in range(0,len(u),48):
            vv = v[start:start+48]
            a = self.temporal(vv[:,1]+self.P[1]/2)
            b = self.temporal(-vv[:,1]+self.P[1]/2)
            spatial = np.exp(-self.ell**2*(vv[:,0]**2+self.P[0]**2/4))
            result[start:start+48] = 2*spatial*(np.real(a*b)@self.source)
        return result


def integrate(config):
    radial,angular,source = config
    P,ell,w = np.array([1.,.7]),.16,.08
    p = np.linalg.norm(P)
    nodes,weights = leggauss(radial)
    theta = (np.arange(angular)+.5)*2*np.pi/angular
    edges = sorted(set([0.,p/2,p,2*p,4.,8.,16.,32.,64.,128.,192.]))
    rho = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a,b in zip(edges[:-1],edges[1:])])
    wr = np.concatenate([(b-a)*weights/2 for a,b in zip(edges[:-1],edges[1:])])
    u = np.stack((rho[:,None]*np.cos(theta),rho[:,None]*np.sin(theta)),axis=-1).reshape(-1,2)
    measure = np.repeat(wr*rho/(2*np.pi*angular),angular)
    W = CapWeight(P,ell,source=source).values(u)
    k,l = u+[p/2,0],u-[p/2,0]
    r,s = np.linalg.norm(k,axis=1),np.linalg.norm(l,axis=1)
    Q = r+s
    a,b = u[:,0],u[:,1]
    common = C*W*np.exp(-Q*w)
    sigma = common*(w*(.5-2*a*a/Q**2)-2*a*a/Q**3)
    c2 = p*p*sigma
    Bll = np.sum(k*l,axis=1)-r*s-2*k[:,0]*l[:,0]
    c0ll = common*(Bll*(2*w/Q**2+2/Q**3)+1/Q)-w*w*c2
    c0lt = -4*common*a*b*(w/Q**2+1/Q**3)
    values = np.array([c2,c0ll,c0lt,-2*sigma])@measure
    return dict(config=list(config),real=values.real.tolist(),imag=values.imag.tolist())


def tail_bound(mass,p,w,U):
    def bound(A0,A1):
        return C*mass/(2*np.pi)*np.exp(-2*w*U)*(A0*(U/(2*w)+1/(4*w*w))+A1/(2*w))
    return [float(bound(p*p*w/2,p*p/4)),float(bound(3*w+w**3*p*p/2,3+w*w*p*p/4))]


def make_report():
    configs = [(16,48,24),(24,64,24),(24,64,32)]
    with ProcessPoolExecutor(max_workers=3) as pool:
        runs = list(pool.map(integrate,configs))
    coarse,fine,source = [np.array(r['real']) for r in runs]
    norm = float(np.linalg.norm(fine))
    mass = float(2*sum(source_grid(64,128)[2]))
    tails = tail_bound(mass,np.hypot(1.,.7),.08,192.)
    moderate = np.array([[.3,.6],[.8,-.4],[1.1,.9]])
    stable = CapWeight((1.,.7),.16,source=64).values(moderate)
    reference = np.array([weight((1.,.7),u,.16) for u in moderate])
    weight_error = float(np.max(np.abs(stable-reference)/np.abs(reference)))
    high = np.array([[0.,192.],[192.,0.],[100.,100.]])
    high1 = CapWeight((1.,.7),.16).values(high)
    high2 = CapWeight((1.,.7),.16,order=128).values(high)
    high_error = float(np.max(np.abs(high1-high2))/mass)
    quadrature = float(np.linalg.norm(fine-coarse)/norm)
    source_error = float(np.linalg.norm(fine-source)/norm)
    imag = max(float(np.linalg.norm(r['imag'])/norm) for r in runs)
    shear_error = float(abs(fine[2]-coarse[2])+abs(fine[2]-source[2])+tails[1])
    gates = dict(quadrature=quadrature<1e-4,source_refinement=source_error<1e-4,
                 real_symmetry=imag<1e-10,stable_weight=weight_error<1e-10,
                 high_momentum=bool(np.all(np.isfinite(high1))) and high_error<1e-10,
                 tail=max(tails)/norm<1e-6)
    paths = ['scripts/holographic_bulk_cap_loop.py','scripts/holographic_bulk_cap_radial.py',
             'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_cap_loop_protocol_20261013.md','tests/test_holographic_bulk_cap_loop.py']
    return dict(runs=runs,quadrature_refinement=quadrature,source_refinement=source_error,
                imaginary_relative=imag,weight_error=weight_error,high_momentum_error=high_error,
                tail_estimates=tails,shear_error_estimate=shear_error,shear_resolved=bool(abs(fine[2])>10*shear_error),
                gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap loop replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
