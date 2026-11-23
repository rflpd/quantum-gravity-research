"""Boundary-location sensitivity of the relative DN response."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_cap_join_dn as dn
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-join-dn-box-v1/report.json'
CASES = [((3.,4.,2.), (56,128,192,64,384)),
         ((4.,4.,2.), (76,128,192,64,384)),
         ((3.,5.,2.), (56,160,192,64,384)),
         ((3.,4.,3.), (56,128,192,64,384)),
         ((4.,5.,3.), (76,160,192,64,384)),
         ((4.,5.,3.), (100,208,256,80,512))]


def calculate_case(case):
    box, config = case
    previous = dn.L, dn.T, dn.Z
    try:
        dn.L, dn.T, dn.Z = box
        result = dn.calculate(config)
        result['box'] = list(box)
        return result
    finally:
        dn.L, dn.T, dn.Z = previous


def make_report():
    completed = {}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(calculate_case,c):c for c in CASES}
        for future in as_completed(futures):
            case = futures[future]
            completed[case] = future.result()
            print(json.dumps({k:v for k,v in completed[case].items()
                              if k != 'mode_responses'}), flush=True)
    runs = [completed[c] for c in CASES]
    base = runs[0]['response']
    changes = {name:abs(run['response']/base-1)
               for name,run in zip(('x_box','y_box','z_box','joint_box'),runs[1:5])}
    changes['large_box_resolution'] = abs(runs[5]['response']/runs[4]['response']-1)
    gates = {name:value<1e-3 for name,value in changes.items()}
    old_path = 'data/derived/holographic-bulk-cap-join-dn-refinement-v1/report.json'
    old = json.loads((ROOT/old_path).read_text())
    paths = list(old['provenance']) + [old_path,
        'scripts/holographic_bulk_cap_join_dn_box.py',
        'docs/holographic_bulk_cap_join_dn_box_protocol_20261014.md',
        'tests/test_holographic_bulk_cap_join_dn_box.py']
    return dict(runs=runs,changes=changes,gates=gates,
                all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Fixed-source box sensitivity, not entropy or an infinite-box limit.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['changes'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed box gates retained')
