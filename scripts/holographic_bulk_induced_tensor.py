"""Symmetric induced tensor response including growing radial metric."""
import argparse
import json

import numpy as np
import sympy as sp
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss

from holographic_bulk_growing_bridge import growing
from holographic_bulk_nonuniform_uv import independent_plane
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-induced-tensor-v1/report.json'


def intrinsic(ell,p,polarization,order=144):
    if polarization not in ('LL','TT'):
        raise ValueError('Use diagonal polarization')
    v = ell*p
    nodes,weights = leggauss(order)
    cosine = np.cos((nodes+1)*np.pi/4)
    weights = weights/2
    def integrand(u):
        r = np.sqrt((u-v/2)**2+u*v*(1+cosine))
        t = np.sqrt((u-v/2)**2+u*v*(1-cosine))
        Q = r+t
        d = u*v*cosine
        sinhc = np.ones_like(d)
        np.divide(np.sinh(d),d,out=sinhc,where=d!=0)
        X = 2*u*u*cosine*cosine if polarization=='LL' else 2*u*u*(1-cosine*cosine)+v*v/2
        kernel = -X*np.exp(-u*u-v*v/4)*(np.cosh(d)/Q-Q*sinhc/2)
        return float(u*np.dot(weights,kernel)/(2*np.pi*ell**3))
    edges = sorted(set([0.,v/2,v,.1,1.,3.,8.]))
    return float(sum(quad(integrand,a,b,epsabs=1e-11,epsrel=1e-11,limit=200)[0]
                     for a,b in zip(edges[:-1],edges[1:])))


def shear_control(u,v):
    theta = np.arange(512)*2*np.pi/512
    co,si = np.cos(theta),np.sin(theta)
    r = np.sqrt((u-v/2)**2+u*v*(1+co))
    t = np.sqrt((u-v/2)**2+u*v*(1-co))
    Q = r+t
    d = u*v*co
    sinhc = np.ones_like(d)
    np.divide(np.sinh(d),d,out=sinhc,where=d!=0)
    return float(np.mean(-4*u*u*co*si*np.exp(-u*u-v*v/4)*(np.cosh(d)/Q-Q*sinhc/2)))


def algebra():
    al,at,ac,r,t,d,p = sp.symbols('al at ac r t d p')
    contraction = sp.symbols('kAl')
    trace = al+at
    F = trace*(r*t+d)-2*contraction
    X = 2*contraction+trace*p*p/2
    identity = sp.factor((F-trace*(r+t)**2/2+X).subs(d,(r*r+t*t-p*p)/2))
    f0,transverse = sp.symbols('f0 transverse')
    raw = sp.diag(f0,f0+transverse)
    momentum = sp.Matrix([[p,0]])
    ward = momentum*(raw-f0*sp.eye(2))
    curvature = 2*(p*p*trace-p*p*al)
    return dict(endpoint_identity=identity==0,ward_transverse=all(v==0 for v in ward),
                curvature_polarization=sp.expand(curvature-2*p*p*at)==0)


def make_report():
    rows = []
    for ell in (.08,.16,.3):
        for p in (.5,1.,2.):
            ll = intrinsic(ell,p,'LL')
            tt = intrinsic(ell,p,'TT')-growing(ell,p,.04)
            f0 = 1/(8*np.sqrt(np.pi)*ell**3)
            target = float(sum(independent_plane(ell,p,.04)))-f0
            lowll = intrinsic(ell,p,'LL',96)
            lowtt = intrinsic(ell,p,'TT',96)-growing(ell,p,.04,96)
            rows.append(dict(ell=ell,p=p,LL=ll,TT=tt,F0=float(f0),TT_target=target,
                             longitudinal_error=abs(ll-f0),transverse_error=abs(tt-target),
                             refinement=max(abs(ll-lowll),abs(tt-lowtt))))
    shear = [abs(shear_control(u,v)) for u in (.2,.8,2.) for v in (.1,.4,.9)]
    gates = algebra()
    gates.update(longitudinal=max(r['longitudinal_error'] for r in rows)<1e-8,
                 transverse=max(r['transverse_error'] for r in rows)<1e-8,
                 angular_refinement=max(r['refinement'] for r in rows)<1e-8,
                 shear_parity=max(shear)<1e-10)
    paths = ['scripts/holographic_bulk_induced_tensor.py','tests/test_holographic_bulk_induced_tensor.py',
             'docs/holographic_bulk_induced_tensor_protocol_20261013.md',
             'scripts/holographic_bulk_growing_bridge.py','scripts/holographic_bulk_nonuniform_uv.py']
    return dict(rows=rows,shear_max=max(shear),gates={k:bool(v) for k,v in gates.items()},
                all_gates_pass=bool(all(gates.values())),provenance={p:sha(ROOT/p) for p in paths},
                scope='Linear full induced tensor in plane radial-gauge domain; not physical state selection.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full induced tensor replay matches')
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
