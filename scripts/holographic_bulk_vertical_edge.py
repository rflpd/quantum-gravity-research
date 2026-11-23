"""Finite-contour edge diagnostic for the particular metric only."""
import argparse
from functools import lru_cache
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_metric as prepared

OUT=ROOT/'data/derived/holographic-bulk-vertical-edge-v1/report.json'
C=3/np.sqrt(2)


def residue(p,A,b):
    return -6*np.pi*b*p/(A-b*p)**4


def residue_prime(p,A,b):
    return -6*np.pi*b*(A+3*b*p)/(A-b*p)**5


def residue_second(p,A,b):
    return -24*np.pi*b*b*(2*A+3*b*p)/(A-b*p)**6


def contour(p,A,b,rho,order=512):
    x,w=np.polynomial.legendre.leggauss(order)
    theta=np.pi*(x+1)
    q=rho*np.exp(1j*theta)
    W=q*b/(q*b-1)**2
    f=(A-p/q)**-3
    h=-12*C*(A-p/q)**-5/q**2
    return -np.pi*np.dot(w,W*f),-np.pi*np.dot(w,W*h)


@lru_cache(maxsize=4)
def source_nodes(ns,nphi):
    x,eta,w=prepared.source_grid(ns,nphi)
    point=np.concatenate((x+1j*eta,x-1j*eta))
    weights=np.concatenate((w,w))
    q=(prepared.BALL+point)/(prepared.BALL-point)
    y=np.log(abs(q))
    phase=q/abs(q)
    omega=prepared.BALL/(np.cosh(y)+phase.real)
    return y,phase,weights/omega**3


def smeared(Y,alpha,rho,ns=96,nphi=192,order=24):
    y,b,w=source_nodes(ns,nphi)
    A=2*np.cosh(Y-y)
    target=np.dot(w,-6*np.pi*C*b/A**4)
    x,weights=np.polynomial.legendre.leggauss(order)
    u=(x+1)*rho/2
    weights=weights*rho/2
    integrated=np.zeros_like(b)
    smooth=np.zeros_like(b)
    for t,weight in zip(u,weights):
        decay=np.exp(-alpha*A*t)
        integrated+=weight*(-6*np.pi*b*t/A**2/(1-b*t)**4)*alpha**2*decay
        smooth+=weight*24*np.pi*C*b*b/A**4*(2+3*b*t)/(1-b*t)**6*decay
    a=A*rho
    edge=C*(residue_prime(a,A,b)+alpha*residue(a,A,b))*np.exp(-alpha*a)
    full=target-C*np.dot(w,integrated)
    independent=np.dot(w,smooth+edge)
    return dict(target=complex(target),full=complex(full),independent=complex(independent),
                smooth=complex(np.dot(w,smooth)),edge=complex(np.dot(w,edge)))


def pair(z):
    return [float(z.real),float(z.imag)]


def symbolic_checks():
    q,p,A,b=sp.symbols('q p A b',nonzero=True)
    f=-6*sp.pi*b*p/(A-b*p)**4
    computed=-2*sp.pi*b/A**3*sp.diff(q**3/(q*b-1)**2,q,2).subs(q,p/A)/2
    return dict(scalar_residue=sp.simplify(computed-f)==0,
        endpoint=sp.simplify(sp.diff(f,p).subs(p,0)+6*sp.pi*b/A**4)==0,
        second_derivative=sp.simplify(sp.diff(f,p,2)+24*sp.pi*b*b*(2*A+3*b*p)/(A-b*p)**6)==0)


def make_report():
    contour_rows,rows=[],[]
    A=2.4
    for rho in (.1,.03):
        for ratio in (.4,1.8):
            for tau in (.7,2.,5.2):
                p=A*rho*ratio
                b=np.exp(1j*tau)
                fine=contour(p,A,b,rho)
                low=contour(p,A,b,rho,256)
                predicted=(residue(p,A,b),-C*residue_second(p,A,b)) if ratio<1 else (0j,0j)
                contour_rows.append(dict(rho=rho,ratio=ratio,tau=tau,
                    values=[pair(z) for z in fine],predictions=[pair(z) for z in predicted],
                    error=float(max(abs(a-e)/max(1.,abs(e)) for a,e in zip(fine,predicted))),
                    refinement=float(max(abs(a-e)/max(1.,abs(a)) for a,e in zip(fine,low)))))
    for Y in (0.,.5,1.):
        for alpha in (.7,1.3):
            samples=[]
            for rho in (.1,.05,.025,.0125):
                value=smeared(Y,alpha,rho)
                scale=abs(value['target'])
                samples.append(dict(rho=rho,values={k:pair(v) for k,v in value.items()},
                    limit_error=float(abs(value['full']-value['target'])/scale),
                    route_error=float(abs(value['full']-value['independent'])/scale),
                    omit_edges_error=float(abs(value['smooth']-value['target'])/scale)))
            fine=smeared(Y,alpha,.0125)
            low_source=smeared(Y,alpha,.0125,64,128)
            low_radial=smeared(Y,alpha,.0125,order=16)
            rows.append(dict(Y=Y,alpha=alpha,target=pair(fine['target']),samples=samples,
                source_refinement=float(max(abs(fine[k]-low_source[k]) for k in fine)/abs(fine['target'])),
                radial_refinement=float(max(abs(fine[k]-low_radial[k]) for k in fine)/abs(fine['target']))))
    symbolic=symbolic_checks()
    gates=dict(symbolic=all(symbolic.values()),
        direct_contours=max(r['error'] for r in contour_rows)<1e-8,
        theta_refinement=max(r['refinement'] for r in contour_rows)<1e-8,
        source_refinement=max(r['source_refinement'] for r in rows)<1e-8,
        radial_refinement=max(r['radial_refinement'] for r in rows)<1e-8,
        distribution_routes=max(s['route_error'] for r in rows for s in r['samples'])<1e-9,
        nonzero_target=min(abs(complex(*r['target'])) for r in rows)>1e-8,
        delta_limit=max(r['samples'][-1]['limit_error'] for r in rows)<.01,
        convergence=all(b['limit_error']<a['limit_error']/2 or max(a['limit_error'],b['limit_error'])<1e-12
            for r in rows for a,b in zip(r['samples'][:-1],r['samples'][1:])),
        missing_edges_detected=min(r['samples'][-1]['omit_edges_error'] for r in rows)>.5)
    paths=['docs/holographic_bulk_vertical_edge_protocol_20261013.md',
        'scripts/holographic_bulk_vertical_edge.py','tests/test_holographic_bulk_vertical_edge.py',
        'scripts/holographic_bulk_metric.py','scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py','data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(rows=rows,contour_rows=contour_rows,symbolic=symbolic,gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Declared derivative extension on right null horizon; not physical propagator or full QES term.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full particular vertical-edge replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload+'\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__=='__main__':
    main()
