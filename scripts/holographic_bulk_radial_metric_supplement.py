#!/usr/bin/env python3
"""Independent radial differences of the computed local metric values."""

import argparse
import json
import numpy as np

import holographic_bulk_radial_metric as radial
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-radial-metric-supplement-v1/report.json'


def make_report():
    rows = []
    for z,x,y in ((.08,.2,.03),(.2,-.15,.06)):
        target = 8*np.pi*radial.wall_source.source_stress((z,x,y),.04,96,192)[1:,1:]
        controls = []
        for step in (.001,.0005):
            values = np.array([radial.metric_jets(z+k*step,x,y)[0] for k in (-2,-1,0,1,2)])
            first = (values[0]-8*values[1]+8*values[3]-values[4])/(12*step)
            second = (-values[0]+16*values[1]-30*values[2]+16*values[3]-values[4])/(12*step**2)
            evolution = second-first/z
            actual = (np.eye(2)*np.trace(evolution)-evolution)/2
            controls.append(dict(step=step,values=values.tolist(),einstein=actual.tolist(),
                relative_error=float(np.linalg.norm(actual-target)/np.linalg.norm(target))))
        rows.append(dict(point=[z,x,y],target=target.tolist(),controls=controls))
    gates = dict(independent_radial_evolution=all(r['controls'][1]['relative_error']<1e-6 and
        (r['controls'][1]['relative_error']<r['controls'][0]['relative_error'] or
         max(c['relative_error'] for c in r['controls'])<1e-8) for r in rows))
    paths = ['scripts/holographic_bulk_radial_metric_supplement.py',
             'scripts/holographic_bulk_radial_metric.py','scripts/holographic_bulk_wall_constraints.py',
             'scripts/holographic_bulk_metric.py','scripts/entropy_remainder_bounds.py',
             'scripts/holographic_report_replay.py',
             'docs/holographic_bulk_radial_metric_supplement_protocol_20261012.md',
             'data/derived/holographic-bulk-radial-metric-v1/report.json']
    return dict(rows=rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},postproduction=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full independent radial-difference replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
