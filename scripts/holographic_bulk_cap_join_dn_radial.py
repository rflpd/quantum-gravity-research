"""Remove the radial wall without fitting finite-wall responses."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn as dn
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-join-dn-radial-v1/report.json'
BASE=(56,128,192,64,384)
CASES=[('wall',3.,BASE),('wall',6.,BASE),('wall',10.,BASE),
       ('decay',8.,BASE),('decay',10.,BASE),
       ('decay',10.,(56,128,256,64,384)),
       ('decay',10.,(76,128,192,64,384)),
       ('decay',10.,(56,160,192,64,384))]


def decay(energy,z):
    energy=np.asarray(energy)[:,None]
    value=np.exp(-energy*np.asarray(z)[None,:])
    return value,-energy*value


def tail_bound(radius):
    if radius<=0:
        raise ValueError('Positive integration radius required')
    return float(np.exp(-radius*radius)*(radius/4+(np.exp(-2)+.75)/(2*radius)))


def calculate_case(case):
    kind,radius,config=case
    old_z,old_radial=dn.Z,dn.radial
    try:
        dn.Z=radius
        if kind=='decay':
            dn.radial=decay
        elif kind!='wall':
            raise ValueError('Unknown radial boundary condition')
        result=dn.calculate(config)
        result.update(kind=kind,radius=radius)
        return result
    finally:
        dn.Z,dn.radial=old_z,old_radial


def make_report():
    completed={}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures={pool.submit(calculate_case,c):c for c in CASES}
        for future in as_completed(futures):
            c=futures[future]
            completed[c]=future.result()
            print(json.dumps({k:v for k,v in completed[c].items()
                              if k!='mode_responses'}),flush=True)
    runs=[completed[c] for c in CASES]
    base=runs[4]['response']
    changes={name:abs(runs[i]['response']/base-1) for name,i in
             [('wall10',2),('radius',3),('radial_quadrature',5),('x',6),('y',7)]}
    gates={name:value<1e-3 for name,value in changes.items()}
    paths=['scripts/holographic_bulk_cap_join_dn_radial.py',
           'tests/test_holographic_bulk_cap_join_dn_radial.py',
           'docs/holographic_bulk_cap_join_dn_radial_protocol_20261014.md',
           'docs/holographic_bulk_cap_clock_results_20261014.md']
    original=json.loads((ROOT/'data/derived/holographic-bulk-cap-join-dn-v1/report.json').read_text())
    paths+=list(original['provenance'])
    return dict(runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                absolute_radial_tail_bounds={str(r):261*tail_bound(r)/(2*dn.ELL**2) for r in (8.,10.)},
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Radial wall removal at fixed lateral box, not full AdS or entropy.')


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
        raise SystemExit('Failed radial gates retained')
