"""Resolve conditional scalar and combined join responses for an even probe."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_banded_plane as banded
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-continuum-sewing-v1/report.json'


def covariances(h,sw):
    total=2*((h*sw)@h.conj().T).real
    conditional=4*((h.imag*sw)@h.imag.T)
    joined=2*((h*sw)@h.T).real
    return total,conditional,joined


def calculate(fine):
    orders=banded.FINE if fine else banded.BASE
    korders=(48,128) if fine else (32,96)
    positive,wp=banded.bands(banded.EDGES,orders)
    q,w=np.r_[-positive[::-1],positive],np.r_[wp[::-1],wp]
    _,centers,sw=banded.plane.dn.source_grid(64,128)
    h=banded.source.transform(q,centers,128)
    matrices=covariances(h,sw)
    covariance_error=float(np.linalg.norm(matrices[0]-matrices[1]-matrices[2])/np.linalg.norm(matrices[0]))
    weighted=[matrix*w[:,None]*w[None,:]/(2*np.pi)**2 for matrix in matrices]
    prepared=banded.eta.prepare(q,192)
    k,wk=banded.bands((0.,1.,48.),korders)
    responses=np.zeros(3)
    for wave,weight in zip(k,wk):
        kernel=banded.radial.moment_kernel(wave,q,prepared)
        factor=-2*weight*np.exp(-banded.plane.dn.ELL**2*wave*wave)
        responses+=factor*np.array([np.einsum('ij,ji->',matrix,kernel) for matrix in weighted])
    scale=max(abs(responses))
    return dict(fine=fine,total=float(responses[0]),conditional=float(responses[1]),
                joined=float(responses[2]),covariance_identity_error=covariance_error,
                response_identity_error=float(abs(responses[0]-responses[1]-responses[2])/scale),
                source_linear_logZ_derivatives=(-responses/np.sqrt(2)).tolist())


def make_report():
    completed={}
    with ProcessPoolExecutor(max_workers=2) as pool:
        futures={pool.submit(calculate,f):f for f in (False,True)}
        for future in as_completed(futures):
            fine=futures[future]
            completed[fine]=future.result()
            print(json.dumps(completed[fine]),flush=True)
    runs=[completed[False],completed[True]]
    previous='data/derived/holographic-bulk-cap-banded-refinement-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    changes={name:abs(runs[1][name]/runs[0][name]-1) for name in ('total','conditional','joined')}
    agreement=max(abs(runs[i]['total']/old['runs'][j]['response']-1) for i,j in ((0,0),(1,5)))
    gates=dict(covariance_identity=max(r['covariance_identity_error'] for r in runs)<1e-10,
               response_identity=max(r['response_identity_error'] for r in runs)<1e-10,
               channel_refinement=max(changes.values())<1e-3,full_response_agreement=agreement<1e-8)
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_continuum_sewing.py',
        'tests/test_holographic_bulk_cap_continuum_sewing.py',
        'docs/holographic_bulk_cap_continuum_sewing_protocol_20261014.md']
    return dict(runs=runs,changes=changes,full_response_agreement=agreement,
                gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='One even metric probe of conditional/combined join response, not gravitational canonical momentum.')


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
    print(json.dumps(report['changes'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed continuum sewing gates retained')
