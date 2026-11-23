"""Fixed-spacing, pointwise periodic-box refinement of the full cap metric."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_cap_position import reconstruct
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-box-v1/report.json'
ANCHOR = ROOT/'data/derived/holographic-bulk-cap-position-v2/report.json'


def distances(a,b):
    a,b = np.array(a),np.array(b)
    weights = np.array([1.,2.,1.])
    return np.sqrt(np.sum(weights*(a-b)**2,axis=1)/np.sum(weights*b*b,axis=1)).tolist()


def make_report():
    previous = json.loads(ANCHOR.read_text())
    for path,digest in previous['provenance'].items():
        if sha(ROOT/path)!=digest:
            raise ValueError('Changed anchor input: '+path)
    anchor = previous['runs'][3]
    configs = [(425,10.,16,12),(511,6.*511/255,16,12)]
    with ProcessPoolExecutor(max_workers=2) as pool:
        new = list(pool.map(reconstruct,configs))
    runs = [anchor]+new
    changes = [distances(runs[i]['metric'],runs[i+1]['metric']) for i in range(2)]
    gates = dict(pointwise_box=all(b<a and b<.005 for a,b in zip(changes[0],changes[1])),
                 wall=max(r['wall_residual'] for r in runs)<1e-10,
                 zero_trace=max(r['zero_trace_error'] for r in runs)<1e-10,
                 fixed_spacing=max(abs(2*r['config'][1]/r['config'][0]-12/255) for r in runs)<1e-14)
    paths = ['scripts/holographic_bulk_cap_box.py','scripts/holographic_bulk_cap_position.py',
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_cap_box_protocol_20261013.md','tests/test_holographic_bulk_cap_box.py',
             'data/derived/holographic-bulk-cap-position-v2/report.json']
    return dict(runs=runs,pointwise_changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                anchor_inputs_verified=len(previous['provenance']),provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full box refinement replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
