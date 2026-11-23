"""Independent high-cutoff source and helper refinements."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_banded_plane as banded
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-banded-refinement-v1/report.json'
CASES=[('base',64,128,1,192,False),('source',80,128,1,192,False),
       ('transition',64,256,1,192,False),('eta',64,128,2,192,False),
       ('radial',64,128,1,256,False),('joint_momenta',64,128,1,192,True)]


def calculate(case):
    name,source,transition,eta,radial,joint=case
    orders=banded.FINE if joint else banded.BASE
    korders=(48,128) if joint else (32,96)
    positive,wp=banded.bands(banded.EDGES,orders)
    q,w=np.r_[-positive[::-1],positive],np.r_[wp[::-1],wp]
    covariance=banded.source.covariance(q,source,transition)
    weighted=covariance*w[:,None]*w[None,:]/(2*np.pi)**2
    prepared=banded.eta.prepare(q,radial,eta)
    k,wk=banded.bands((0.,1.,48.),korders)
    values=np.array([np.einsum('ij,ji->',weighted,banded.radial.moment_kernel(wave,q,prepared)) for wave in k])
    response=float(-2*np.dot(wk*np.exp(-banded.plane.dn.ELL**2*k*k),values))
    return dict(config=list(case),response=response)


def make_report():
    completed={}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures={pool.submit(calculate,c):c for c in CASES}
        for future in as_completed(futures):
            case=futures[future]
            completed[case]=future.result()
            print(json.dumps(completed[case]),flush=True)
    runs=[completed[c] for c in CASES]
    previous='data/derived/holographic-bulk-cap-banded-plane-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    base=runs[0]['response']
    changes={r['config'][0]:abs(r['response']/base-1) for r in runs[1:]}
    baseline=abs(base/old['runs'][1]['response']-1)
    gates={name:value<1e-4 for name,value in changes.items()}
    gates['baseline_agreement']=baseline<1e-8
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_banded_refinement.py',
        'tests/test_holographic_bulk_cap_banded_refinement.py',
        'docs/holographic_bulk_cap_banded_refinement_protocol_20261014.md']
    return dict(runs=runs,empirical_relative_changes=changes,baseline_relative_error=baseline,
                analytic_omitted_q_tail_bound=old['certified_q_tail_bound'],
                analytic_exact_arithmetic_series_bound=7.646e-12,
                certified_total_error=None,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Component refinement of one fixed-source metric derivative, not full entropy or time-join momentum.')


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
    print(json.dumps(report['empirical_relative_changes'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed high-cutoff refinement gates retained')
