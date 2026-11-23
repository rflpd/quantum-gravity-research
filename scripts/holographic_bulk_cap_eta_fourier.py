"""Frequency-scaled Fourier transform of the localized metric probe."""
import argparse
from functools import lru_cache
import json
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn_plane as plane
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-eta-fourier-v1/report.json'


@lru_cache(maxsize=8)
def weighted_nodes(order):
    x,w=roots_legendre(order)
    y=.6*x
    weights=.6*w*plane.dn.bump(y)
    y.setflags(write=False);weights.setflags(write=False)
    return y,weights


def transform(difference,multiplier=1):
    values=np.asarray(difference,dtype=float)
    if not np.all(np.isfinite(values)) or multiplier not in (1,2):
        raise ValueError('Finite differences and multiplier1 or2 required')
    if not values.size:
        return np.empty_like(values)
    order=multiplier*max(192,int(np.ceil(.6*np.max(abs(values))))+192)
    y,w=weighted_nodes(order)
    flat=values.ravel()
    result=np.empty_like(flat)
    for start in range(0,len(flat),256):
        part=flat[start:start+256]
        result[start:start+len(part)]=np.cos(part[:,None]*y)@w
    return result.reshape(values.shape)


def prepare(q,order,multiplier=1):
    A=transform(q[:,None]-q[None,:],multiplier)
    z,w=plane.dn.quadrature(0.,10.,order)
    return A,z,w


def reference(d):
    return quad(lambda y:float(plane.dn.bump(np.array([y]))[0]),-.6,.6,
                weight='cos',wvar=d,epsabs=1e-13,epsrel=1e-11,limit=300)[0]


def response(multiplier):
    original=plane.prepare
    try:
        plane.prepare=lambda q,order:prepare(q,order,multiplier)
        return plane.calculate(plane.CASES[0])['response']
    finally:
        plane.prepare=original


def make_report():
    grid=np.linspace(0.,2048.,4097)
    coarse,fine=transform(grid),transform(grid,2)
    change=float(np.max(abs(coarse-fine)))
    selected=np.array([0.,1.,48.,96.,256.,512.,1024.,1536.,2048.])
    expected=np.array([reference(d) for d in selected])
    actual=transform(selected)
    y,w=plane.dn.quadrature(-.6,.6,192)
    old=(np.cos(selected[:,None]*y)*(w*plane.dn.bump(y))).sum(axis=1)
    responses=[response(m) for m in (1,2)]
    previous='data/derived/holographic-bulk-cap-join-dn-plane-v1/report.json'
    previous_report=json.loads((ROOT/previous).read_text())
    agreement=abs(responses[0]/previous_report['runs'][0]['response']-1)
    refinement=abs(responses[1]/responses[0]-1)
    gates=dict(grid_refinement=change<1e-11,reference=float(np.max(abs(actual-expected)))<1e-11,
               old_aliasing_reproduced=bool(abs(old[-1]-expected[-1])>.01),
               response_agreement=agreement<1e-6,response_refinement=refinement<1e-6)
    paths=list(previous_report['provenance'])+[previous,
        'scripts/holographic_bulk_cap_eta_fourier.py',
        'tests/test_holographic_bulk_cap_eta_fourier.py',
        'docs/holographic_bulk_cap_eta_fourier_protocol_20261014.md']
    return dict(grid_max_absolute_change=change,selected=selected.tolist(),
                values=actual.tolist(),reference_values=expected.tolist(),old_values=old.tolist(),
                responses=responses,response_agreement=agreement,response_refinement=refinement,
                gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Sampled perturbation-transform accuracy, not uniform error or Q1024 response.')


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
    print(json.dumps({k:report[k] for k in ('gates','grid_max_absolute_change','response_agreement')},indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed eta-transform gates retained')
