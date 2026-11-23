"""Total finite metric gauge map on the actual RT semicircle."""
import argparse
import json

import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_metric as prepared

OUT=ROOT/'data/derived/holographic-bulk-finite-map-surface-v1/report.json'
C=3/np.sqrt(2)


def local(y,ns=64,nphi=128,radial=24):
    R=prepared.BALL
    z,x=R/np.cosh(y),R*np.tanh(y)
    bx,eta,w=prepared.source_grid(ns,nphi)
    w=2*w
    dx=x-bx
    rho2=dx*dx+eta*eta
    den=z*z+rho2
    f=np.dot(w,z**3/den**3)
    fx=np.dot(w,-6*z**3*dx/den**4)
    fz=np.dot(w,3*z*z/den**3-6*z**4/den**4)
    fxx=np.dot(w,-6*z**3/den**4+48*z**3*dx*dx/den**5)
    fzx=np.dot(w,-18*z*z*dx/den**4+48*z**4*dx/den**5)
    fzz=np.dot(w,6*z/den**3-42*z**3/den**4+48*z**5/den**5)
    nodes,weights=np.polynomial.legendre.leggauss(radial)
    I,Dx,Dxx=0.,0.,0.
    for t,wt in zip(z*(nodes+1)/2,z*weights/2):
        d=t*t+rho2
        I+=wt*np.dot(w,t*t/d**3)
        Dx+=wt*np.dot(w,(z*z-t*t)*(-6*dx*t*t/d**4))
        Dxx+=wt*np.dot(w,(z*z-t*t)*t*t*(-6/d**4+48*dx*dx/d**5))
    gz=C*z*(z*fz-I)/2
    gx=C*(Dx+2*z*z*fx)/4
    tangent=gx/R-x*gz/(R*z)
    normal=gz/R+x*gx/(R*z)
    qpart=-C*np.array([[z*z*fzz+z*fz-f,z*z*fzx+z*fx],
                      [z*z*fzx+z*fx,z*z*fxx-z*fz-f]])
    qcomp=np.array([[0.,0.],[0.,C*(f+I)+C*Dxx/2]])
    u=np.array([-z*x/R,z*z/R])
    area=float(u@(qcomp-qpart)@u/(2*z*z))
    shape=prepared.endpoint_shift(y,ns=ns,nphi=nphi)/2
    return dict(tangent=float(tangent),normal=float(normal),area=area,
                shape=float(shape),pair=float(shape*normal))


def integrated(L,order=96,ns=64,nphi=128,radial=24):
    nodes,weights=np.polynomial.legendre.leggauss(order)
    values=[local(float(y),ns,nphi,radial) for y in L*nodes]
    endpoints=local(L,ns,nphi,radial)['tangent']-local(-L,ns,nphi,radial)['tangent']
    area=L*np.dot(weights,[v['area'] for v in values])
    pair=L*np.dot(weights,[v['pair'] for v in values])
    return dict(L=L,area=float(area),endpoint=float(endpoints),
                area_error=float(abs(area-endpoints)),shape_pair=float(pair))


def make_report():
    derivatives=[]
    for y in [-2.,-.7,0.,.7,2.]:
        value=local(y)
        errors=[]
        for step in [1e-4,5e-5]:
            derivative=(local(y+step)['tangent']-local(y-step)['tangent'])/(2*step)
            errors.append(abs(derivative-value['area']))
        derivatives.append(dict(Y=y,values=value,derivative_errors=errors))
    rows=[integrated(L) for L in [2.,4.,6.,8.]]
    reference=rows[-1]['shape_pair']
    refinements={name:abs(result['shape_pair']/reference-1) for name,result in [
        ('surface',integrated(8.,64)),('radial',integrated(8.,radial=40)),
        ('source',integrated(8.,ns=96,nphi=192))]}
    gates=dict(local_area_identity=max(r['derivative_errors'][-1] for r in derivatives)<1e-9,
        integrated_area_identity=max(r['area_error'] for r in rows)<1e-10,
        endpoint_exhaustion=all(abs(b['area'])<abs(a['area']) for a,b in zip(rows,rows[1:])) and abs(rows[-1]['area'])<1e-8,
        nonzero_normal=max(abs(r['values']['normal']) for r in derivatives)>1e-8,
        nonzero_shape_pair=abs(reference)>1e-12,
        shape_exhaustion=abs(rows[-2]['shape_pair']/reference-1)<1e-6,
        refinements=max(refinements.values())<1e-6)
    paths=['docs/holographic_bulk_finite_map_surface_protocol_20261013.md',
        'scripts/holographic_bulk_finite_map_surface.py','tests/test_holographic_bulk_finite_map_surface.py',
        'scripts/holographic_bulk_metric.py']
    return dict(derivatives=derivatives,rows=rows,refinements=refinements,gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Actual-source finite gauge-map surface data and leading geometric matter shape pairing; not full QES entropy.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full finite-map surface replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gate failure preserved')


if __name__=='__main__':
    main()
