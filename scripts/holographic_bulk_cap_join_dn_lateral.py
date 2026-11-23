"""Lateral wall sensitivity with the radial wall removed."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn as dn
from holographic_bulk_cap_join_dn_radial import calculate_case as radial_case,tail_bound
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-join-dn-lateral-v1/report.json'
CASES=[((3.,4.),(56,128,192,64,768)),
       ((6.,4.),(112,128,192,64,768)),
       ((3.,8.),(56,256,192,64,768)),
       ((6.,8.),(112,256,192,64,768)),
       ((6.,8.),(144,256,192,64,768)),
       ((6.,8.),(112,320,192,64,768)),
       ((6.,8.),(112,256,192,80,768)),
       ((6.,8.),(112,256,192,64,1024)),
       ((6.,8.),(112,256,256,64,768))]


def calculate_case(case):
    box,config=case
    previous=dn.L,dn.T
    try:
        dn.L,dn.T=box
        result=radial_case(('decay',10.,config))
        result['lateral_box']=list(box)
        return result
    finally:
        dn.L,dn.T=previous


def make_report():
    completed={}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures={pool.submit(calculate_case,c):c for c in CASES}
        for future in as_completed(futures):
            case=futures[future]
            completed[case]=future.result()
            print(json.dumps({k:v for k,v in completed[case].items()
                              if k!='mode_responses'}),flush=True)
    runs=[completed[c] for c in CASES]
    changes={name:abs(runs[i]['response']/runs[0]['response']-1)
             for name,i in [('x_box',1),('y_box',2),('joint_box',3)]}
    changes.update({name:abs(runs[i]['response']/runs[3]['response']-1)
                    for name,i in [('x_modes',4),('y_modes',5),('source',6),
                                   ('projection',7),('radial',8)]})
    gates={name:value<1e-3 for name,value in changes.items()}
    previous='data/derived/holographic-bulk-cap-join-dn-radial-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_join_dn_lateral.py',
        'tests/test_holographic_bulk_cap_join_dn_lateral.py',
        'docs/holographic_bulk_cap_join_dn_lateral_protocol_20261014.md']
    return dict(runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                absolute_radial_tail_bound=261*tail_bound(10.)/(2*dn.ELL**2),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Lateral sensitivity of relative covariance derivative, not entropy.')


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
        raise SystemExit('Failed lateral gates retained')
