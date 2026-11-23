"""Banded full-plane pilot at the tail-certifiable cutoff."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn_plane as plane
import holographic_bulk_cap_fourier_source as source
import holographic_bulk_cap_eta_fourier as eta
import holographic_bulk_cap_radial_moments as radial
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-banded-plane-v1/report.json'
EDGES=(0.,1.,16.,48.,128.,384.,1024.)
BASE=(24,64,80,64,64,96)
FINE=(32,80,96,96,96,128)
CASES=[('anchor',BASE[:3],(32,96)),('base',BASE,(32,96)),
       ('q_fine',FINE,(32,96)),('k_fine',BASE,(48,128))]


def bands(edges,orders):
    nodes,weights=[],[]
    for a,b,order in zip(edges,edges[1:],orders):
        q,w=plane.dn.quadrature(a,b,order)
        nodes.append(q);weights.append(w)
    return np.concatenate(nodes),np.concatenate(weights)


def calculate(case):
    name,orders,korders=case
    positive,wp=bands(EDGES[:len(orders)+1],orders)
    q,w=np.r_[-positive[::-1],positive],np.r_[wp[::-1],wp]
    covariance=source.covariance(q,64,128)
    weighted=covariance*w[:,None]*w[None,:]/(2*np.pi)**2
    prepared=eta.prepare(q,192)
    k,wk=bands((0.,1.,48.),korders)
    values=np.array([np.einsum('ij,ji->',weighted,radial.moment_kernel(wave,q,prepared)) for wave in k])
    response=float(-2*np.dot(wk*np.exp(-plane.dn.ELL**2*k*k),values))
    return dict(name=name,q_orders=list(orders),k_orders=list(korders),
                q_nodes=len(q),q_cutoff=EDGES[len(orders)],response=response)


def make_report():
    completed={}
    with ProcessPoolExecutor(max_workers=2) as pool:
        futures={pool.submit(calculate,c):c for c in CASES}
        for future in as_completed(futures):
            case=futures[future]
            completed[case]=future.result()
            print(json.dumps(completed[case]),flush=True)
    runs=[completed[c] for c in CASES]
    reports=['data/derived/holographic-bulk-cap-join-dn-plane-control-v1/report.json',
             'data/derived/holographic-bulk-cap-fourier-source-v1/report.json',
             'data/derived/holographic-bulk-cap-eta-fourier-v1/report.json',
             'data/derived/holographic-bulk-cap-radial-moments-v1/report.json',
             'data/derived/holographic-bulk-cap-mass-certificate-v1/report.json']
    loaded=[json.loads((ROOT/p).read_text()) for p in reports]
    anchor=loaded[0]['runs'][-1]['response']
    changes=dict(anchor=abs(runs[0]['response']/anchor-1),
                 q=abs(runs[2]['response']/runs[1]['response']-1),
                 k=abs(runs[3]['response']/runs[1]['response']-1))
    tail=next(x['combined_upper'] for x in loaded[-1]['tail_bounds'] if x['cutoff']==1024)
    gates=dict(anchor=changes['anchor']<1e-6,q=changes['q']<1e-3,k=changes['k']<1e-3,
               tail_budget=tail<3e-8)
    paths=set(reports)
    for report in loaded:
        paths.update(report['provenance'])
    paths.update(['scripts/holographic_bulk_cap_banded_plane.py',
                  'tests/test_holographic_bulk_cap_banded_plane.py',
                  'docs/holographic_bulk_cap_banded_plane_protocol_20261014.md'])
    return dict(runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                certified_q_tail_bound=tail,provenance={p:sha(ROOT/p) for p in sorted(paths)},
                scope='Q1024 pilot with tail bound and momentum refinements, not certified total error or entropy.')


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
        raise SystemExit('Failed banded pilot gates retained')
