"""Stable Fourier transform of the actual smooth capped Gaussian source."""
import argparse
import json
import numpy as np
from scipy.integrate import quad
from scipy.special import erfcx

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn_plane as plane
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-fourier-source-v1/report.json'


def transform(q,b,order=128):
    q=np.atleast_1d(np.asarray(q,dtype=float))
    b=np.atleast_1d(np.asarray(b,dtype=float))
    d,ell=plane.dn.GAP,plane.dn.ELL
    if q.ndim!=1 or b.ndim!=1 or not np.all(np.isfinite(q)) or not np.all(np.isfinite(b)):
        raise ValueError('Finite one-dimensional momenta and centers required')
    if np.any(b>-d):
        raise ValueError('Ket center must lie at or below -GAP')
    a=(-d-b)/ell
    full=np.exp(-1j*q[:,None]*b-.5*ell**2*q[:,None]**2)
    tail=.5*np.exp(-a*a/2+1j*q[:,None]*d)*erfcx((a+1j*ell*q[:,None])/np.sqrt(2))
    y,w=plane.dn.quadrature(-d,-d/2,order)
    gaussian=np.exp(-(y[:,None]-b)**2/(2*ell**2))/(np.sqrt(2*np.pi)*ell)
    transition=(np.exp(-1j*q[:,None]*y)*(w*plane.dn.cap_filter(y)))@gaussian
    return full-tail+transition


def covariance(q,source,order):
    _,b,sw=plane.dn.source_grid(source,2*source)
    h=transform(q,b,order)
    return 2*((h*sw)@h.conj().T).real


def reference(q,b):
    d,ell=plane.dn.GAP,plane.dn.ELL
    result=0j
    for lo,hi,filtered in ((-8.,-d,False),(-d,-d/2,True)):
        def amplitude(y):
            g=np.exp(-(y-b)**2/(2*ell**2))/(np.sqrt(2*np.pi)*ell)
            return g*float(plane.dn.cap_filter(y)) if filtered else g
        real=quad(amplitude,lo,hi,weight='cos',wvar=q,epsabs=1e-13,epsrel=1e-11,limit=300)[0]
        imag=quad(amplitude,lo,hi,weight='sin',wvar=q,epsabs=1e-13,epsrel=1e-11,limit=300)[0]
        result+=real-1j*imag
    return result


def response(order):
    original=plane.source_covariance
    try:
        plane.source_covariance=lambda q,source,projection:covariance(q,source,order)
        return plane.calculate(plane.CASES[0])['response']
    finally:
        plane.source_covariance=original


def make_report():
    q=np.array([0.,1.,48.,128.,512.,1024.])
    b=np.array([-plane.dn.GAP,-.5,-1.,-3.])
    computed=transform(q,b)
    independent=np.array([[reference(wave,center) for center in b] for wave in q])
    errors=abs(computed-independent)
    _,centers,_=plane.dn.source_grid(64,128)
    coarse,fine=transform(q,centers,128),transform(q,centers,256)
    refinement=float(np.max(abs(coarse-fine)))
    responses=[response(order) for order in (128,256)]
    previous='data/derived/holographic-bulk-cap-join-dn-plane-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    old_response=old['runs'][0]['response']
    agreement=abs(responses[0]/old_response-1)
    response_change=abs(responses[1]/responses[0]-1)
    gates=dict(reference=float(np.max(errors))<1e-11,transition=refinement<1e-11,
               finite=bool(np.all(np.isfinite(coarse))),old_response=agreement<1e-6,
               response_refinement=response_change<1e-6)
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_fourier_source.py',
        'tests/test_holographic_bulk_cap_fourier_source.py',
        'docs/holographic_bulk_cap_fourier_source_protocol_20261014.md']
    return dict(momenta=q.tolist(),centers=b.tolist(),reference_absolute_errors=errors.tolist(),
                source_transition_change=refinement,responses=responses,
                old_response_relative_error=agreement,response_refinement=response_change,
                gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='High-frequency source transform audit only; no Q1024 response or full entropy.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps({k:report[k] for k in ('gates','source_transition_change','responses','old_response_relative_error')},indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed source-transform gates retained')
