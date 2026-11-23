"""Full finite-wall radial tensor modes with actual cap Fourier weights."""
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad_vec
from scipy.special import ndtr

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-radial-v1/report.json'
C = 16*np.pi**2/np.sqrt(2)


def weight(P,u,ell,source=64,order=128):
    P,u = np.asarray(P),np.asarray(u)
    p = np.linalg.norm(P)
    e = P/p
    transverse = np.array([-e[1],e[0]])
    v = u[0]*e+u[1]*transverse
    k,l = v+P/2,v-P/2
    bx,eta,sw = source_grid(source,2*source)
    by = -np.abs(eta)
    if ell == 0:
        return sum(np.dot(sw,np.exp(-1j*(P[0]*bx+sign*P[1]*by))) for sign in (-1,1))
    nodes,weights = leggauss(order)
    uy = -GAP+(nodes+1)*GAP/4
    wy = weights*GAP/4*cap_filter(uy)
    density = np.exp(-(uy[:,None]-by)**2/(2*ell**2))/(np.sqrt(2*np.pi)*ell)
    def leg(kx,ky):
        plateau = np.exp(-1j*ky*by-.5*ell**2*ky**2)*ndtr((-GAP-by)/ell+1j*ell*ky)
        transition = (wy*np.exp(-1j*ky*uy))@density
        return np.exp(-1j*kx*bx-.5*ell**2*kx**2)*(plateau+transition)
    return np.dot(sw,leg(k[0],k[1])*leg(-l[0],-l[1])+
                     leg(k[0],-k[1])*leg(-l[0],l[1]))


class Mode:
    def __init__(self,p,u,W,wall):
        self.p,self.W,self.wall = p,W,wall
        self.k,self.l = np.array(u)+[p/2,0],np.array(u)-[p/2,0]
        self.r,self.s = np.linalg.norm(self.k),np.linalg.norm(self.l)
        self.Q,self.d = self.r+self.s,np.dot(self.k,self.l)
        self.B = np.eye(2)*(self.d-self.r*self.s)-(np.outer(self.k,self.l)+np.outer(self.l,self.k))
        _,Tzz,Tzi = self.stress(wall)
        trace = -16*np.pi*wall*Tzz
        tt = -16*np.pi*Tzi[0]/(1j*p)
        lt = 16*np.pi*Tzi[1]/(1j*p)
        self.Pi = np.array([[trace-tt,lt],[lt,tt]])
        self.C2 = (self.Pi-self.remainder_prime(wall))/(2*wall)
        self.C0 = -wall**2*self.C2-self.remainder(wall)

    def stress(self,z):
        pref = -np.sqrt(2)*np.pi*self.W*np.exp(-self.Q*z)
        Tij = pref*z*(np.outer(self.k,self.l)+np.outer(self.l,self.k)-
                      np.eye(2)*(self.r*self.s+self.d-self.Q/(2*z)-1/(2*z*z)))
        Tzz = pref*z*(self.r*self.s-self.d-self.Q/(2*z)+1/(z*z))
        Tzi = pref*1j*(np.array([self.p,0])/2+z*(self.r*self.l-self.s*self.k))
        return Tij,Tzz,Tzi

    def remainder(self,z):
        return -C*self.W*np.exp(-self.Q*z)*(self.B*(2*z/self.Q**2+2/self.Q**3)+np.eye(2)/self.Q)

    def remainder_prime(self,z):
        return C*self.W*np.exp(-self.Q*z)*(2*z*self.B/self.Q+np.eye(2))

    def value(self,z):
        return z*z*self.C2+self.C0+self.remainder(z)

    def direct(self,z):
        def integrand(t):
            Tij,_,_ = self.stress(t)
            forcing = 16*np.pi*(np.eye(2)*np.trace(Tij)-Tij)
            return .5*(z*z/t-t)*forcing
        integral,_ = quad_vec(integrand,self.wall,z,epsabs=1e-12,epsrel=1e-11)
        return (z*z-self.wall**2)*self.Pi/(2*self.wall)+integral


def make_report():
    P = (1.,.7)
    rows = []
    for u in ((.3,.6),(.8,-.4),(1.1,.9)):
        W = weight(P,u,.16)
        m = Mode(np.linalg.norm(P),u,W,.08)
        scale = np.linalg.norm(m.C0)+np.linalg.norm(m.C2)
        rows.append(dict(u=list(u),weight=[float(W.real),float(W.imag)],
                         source_refinement=float(abs(weight(P,u,.16,source=96)-W)/abs(W)),
                         heat_refinement=float(abs(weight(P,u,.16,order=80)-W)/abs(W)),
                         parity_difference=float(abs(weight(P,(u[0],-u[1]),.16)-W)/abs(W)),
                         radial_errors=[float(np.linalg.norm(m.value(z)-m.direct(z))/scale) for z in (.2,.6,1.4)],
                         wall_error=float(np.linalg.norm(m.value(.08))/scale),
                         growing_transverse=float(np.linalg.norm(m.C2[:,1])/scale),
                         constant_shear=[float(m.C0[0,1].real),float(m.C0[0,1].imag)]))
    gates = dict(radial=max(max(r['radial_errors']) for r in rows)<1e-8,
                 wall=max(r['wall_error'] for r in rows)<1e-10,
                 growing_transverse=max(r['growing_transverse'] for r in rows)<1e-10,
                 source_refinement=max(r['source_refinement'] for r in rows)<1e-6,
                 heat_refinement=max(r['heat_refinement'] for r in rows)<1e-6)
    paths = ['scripts/holographic_bulk_cap_radial.py','scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_cap_radial_protocol_20261013.md','tests/test_holographic_bulk_cap_radial.py']
    return dict(rows=rows,gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap radial replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
