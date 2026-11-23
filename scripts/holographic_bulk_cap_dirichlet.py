"""Actual finite-heat cap modes with fixed conformal boundary metric."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_cap_loop import CapWeight
from holographic_bulk_cap_radial import Mode,C
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-dirichlet-v1/report.json'


def coefficients(mode):
    c0 = -mode.remainder(0.)
    c2 = np.zeros((2,2),dtype=complex)
    c2[0,0] = -mode.p**2*c0[1,1]/2
    return c2,c0


def mode_checks():
    P = np.array([1.,.7])
    p = np.linalg.norm(P)
    momenta = np.array([[.3,.6],[.8,-.4],[1.1,.9]])
    weights = CapWeight(P,.16,source=32).values(momenta)
    rows = []
    for u,W in zip(momenta,weights):
        mode = Mode(p,u,W,.08)
        c2,c0 = coefficients(mode)
        for z in (.08,.2,.6):
            q = z*z*c2+c0+mode.remainder(z)
            qp = 2*z*c2+mode.remainder_prime(z)
            Tij,Tzz,Tzi = mode.stress(z)
            qpp = 2*c2+C*W*np.exp(-mode.Q*z)*((2/mode.Q-2*z)*mode.B-mode.Q*np.eye(2))
            forcing = 16*np.pi*(np.eye(2)*np.trace(Tij)-Tij)
            normal = np.trace(qp)/z+p*p*q[1,1]+16*np.pi*Tzz
            momentum = np.array([-1j*p*qp[1,1]-16*np.pi*Tzi[0],
                                 1j*p*qp[0,1]-16*np.pi*Tzi[1]])
            scale = max(np.linalg.norm(q),np.linalg.norm(qp)/z,np.linalg.norm(forcing),16*np.pi*abs(Tzz),1e-30)
            rows.append(dict(u=u.tolist(),z=z,normal=float(abs(normal)/scale),
                             momentum=float(np.linalg.norm(momentum)/scale),
                             evolution=float(np.linalg.norm(qpp-qp/z-forcing)/scale),
                             boundary=float(np.linalg.norm(c0+mode.remainder(0.))/scale)))
    return rows


def integrate(config):
    radial,angular,source,cutoff = config
    P,ell = np.array([1.,.7]),.16
    p = np.linalg.norm(P)
    nodes,weights = leggauss(radial)
    theta = (np.arange(angular)+.5)*2*np.pi/angular
    edges = sorted(set([0.,p/2,p,2*p,4.,8.,16.,32.,64.,float(cutoff)]+
                       ([128.] if cutoff>128 else [])))
    rho = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a,b in zip(edges[:-1],edges[1:])])
    wr = np.concatenate([(b-a)*weights/2 for a,b in zip(edges[:-1],edges[1:])])
    u = np.stack((rho[:,None]*np.cos(theta),rho[:,None]*np.sin(theta)),axis=-1).reshape(-1,2)
    measure = np.repeat(wr*rho/(2*np.pi*angular),angular)
    W = CapWeight(P,ell,source=source).values(u)
    k,l = u+[p/2,0],u-[p/2,0]
    r,s = np.linalg.norm(k,axis=1),np.linalg.norm(l,axis=1)
    Q = r+s
    dot = np.sum(k*l,axis=1)
    B = np.stack((dot-r*s-2*k[:,0]*l[:,0],
                  -(k[:,0]*l[:,1]+k[:,1]*l[:,0]),
                  dot-r*s-2*k[:,1]*l[:,1]))
    identity = np.array([1.,0.,1.])[:,None]
    def rem(z):
        return -C*W*np.exp(-Q*z)*(B*(2*z/Q**2+2/Q**3)+identity/Q)
    c0 = -rem(0.)
    c2 = np.zeros_like(c0)
    c2[0] = -p*p*c0[2]/2
    values = np.concatenate((c2,c0,.08**2*c2+c0+rem(.08),.2**2*c2+c0+rem(.2)),axis=0)@measure
    return dict(config=list(config),real=values.real.tolist(),imag=values.imag.tolist())


def make_report():
    rows = mode_checks()
    configs = ((16,48,24,192),(24,64,24,192),(24,64,32,192),(24,64,24,96))
    with ProcessPoolExecutor(max_workers=4) as pool:
        runs = list(pool.map(integrate,configs))
    coarse,fine,source,cutoff = [np.array(r['real']) for r in runs]
    norm = float(np.linalg.norm(fine))
    changes = dict(quadrature=float(np.linalg.norm(coarse-fine)/norm),
                   source=float(np.linalg.norm(source-fine)/norm),
                   cutoff=float(np.linalg.norm(cutoff-fine)/norm))
    gates = {name:max(r[name] for r in rows)<1e-10 for name in ('normal','momentum','evolution','boundary')}
    gates.update(refinements=max(changes.values())<1e-3,
                 real_symmetry=max(np.linalg.norm(r['imag'])/norm for r in runs)<1e-10)
    gates = {k:bool(v) for k,v in gates.items()}
    paths = ['scripts/holographic_bulk_cap_dirichlet.py','scripts/holographic_bulk_cap_loop.py',
             'scripts/holographic_bulk_cap_radial.py','scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_cap_dirichlet_protocol_20261014.md',
             'tests/test_holographic_bulk_cap_dirichlet.py']
    return dict(rows=rows,runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                layout='C2(LL,LT,TT), C0(LL,LT,TT), q(.08)(LL,LT,TT), q(.2)(LL,LT,TT)',
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Conformal-boundary-matched actual cap mode; not globally selected inverse or actual entropy.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap Dirichlet replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
