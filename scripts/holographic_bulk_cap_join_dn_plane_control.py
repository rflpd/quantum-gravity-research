"""Separate numerical refinements from a conservative q-tail certificate."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn_plane as plane
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-join-dn-plane-control-v1/report.json'
CASES=[('base',192,0,128,0,96),('eta',384,0,128,0,96),
       ('q_split',384,32,128,0,96),('k_split',384,0,128,32,96),
       ('joint',384,32,128,32,96),('fine',384,48,160,48,128)]


def positive_grid(inner,outer):
    if inner==0:
        return plane.dn.quadrature(0.,48.,outer)
    a,wa=plane.dn.quadrature(0.,1.,inner)
    b,wb=plane.dn.quadrature(1.,48.,outer)
    return np.r_[a,b],np.r_[wa,wb]


def first_derivative_tail(cutoff):
    if cutoff<=0:
        raise ValueError('Positive cutoff required')
    ell=plane.dn.ELL
    cstar=np.sqrt(np.pi)/2*(np.exp(-2)+.75)
    return float(cstar*261/ell**2*(16/plane.dn.GAP+1/(np.sqrt(2)*ell))/cutoff)


def calculate(case):
    name,eta,qi,qo,ki,ko=case
    positive,wpositive=positive_grid(qi,qo)
    q,w=np.r_[-positive[::-1],positive],np.r_[wpositive[::-1],wpositive]
    covariance=plane.source_covariance(q,64,768)
    weighted=covariance*w[:,None]*w[None,:]/(2*np.pi)**2
    y,wy=plane.dn.quadrature(-.6,.6,eta)
    difference=q[:,None]-q[None,:]
    # Accumulate without allocating a q-by-q-by-eta tensor.
    A=np.zeros_like(difference)
    for point,weight in zip(y,wy*plane.dn.bump(y)):
        A+=weight*np.cos(difference*point)
    z,wz=plane.dn.quadrature(0.,10.,192)
    k,wk=positive_grid(ki,ko)
    values=np.array([np.einsum('ij,ji->',weighted,plane.kernel(wave,q,(A,z,wz))) for wave in k])
    response=float(-2*np.dot(wk*np.exp(-plane.dn.ELL**2*k*k),values))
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
    base=runs[0]['response']
    changes={run['config'][0]:abs(run['response']/base-1) for run in runs[1:]}
    changes['joint_to_fine']=abs(runs[-1]['response']/runs[-2]['response']-1)
    bound=first_derivative_tail(48.)
    gates={name:value<1e-3 for name,value in changes.items()}
    gates['first_derivative_certificate']=bound<1e-3*abs(base)
    previous='data/derived/holographic-bulk-cap-join-dn-plane-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_join_dn_plane_control.py',
        'tests/test_holographic_bulk_cap_join_dn_plane_control.py',
        'docs/holographic_bulk_cap_join_dn_plane_control_protocol_20261014.md']
    return dict(runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                first_derivative_absolute_tail_bound=bound,
                certificate_relative_to_response=bound/abs(base),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Numerical checks and sufficiency test of one q-tail bound, not entropy.')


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
    print(json.dumps(dict(changes=report['changes'],tail_bound=report['first_derivative_absolute_tail_bound']),indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed certificate gates retained')
