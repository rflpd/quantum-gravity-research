#!/usr/bin/env python3
"""Postproduction one-axis quadrature controls for the split-source audit."""

import argparse
import json

import holographic_bulk_point_split as split
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-point-split-refinement-v1/report.json'
CONFIGS = ((80,128),(128,128),(80,256),(128,256))


def comparison(values,reference):
    return dict(radial=[abs(values[0]-values[1])/reference,
                       abs(values[2]-values[3])/reference],
        angular=[abs(values[0]-values[2])/reference,
                 abs(values[1]-values[3])/reference])


def make_report():
    original = json.loads(split.OUT.read_text())
    if any(sha(ROOT/p)!=digest for p,digest in original['provenance'].items()):
        raise ValueError('Frozen production dependency changed')
    rows = []
    for row in original['rows']:
        values = [split.chi_polar(row['lam'],*config) for config in CONFIGS]
        rows.append(dict(kind='constant_source',lam=row['lam'],values=values,
            previous_finest_error=abs(values[-1]-row['polar'][-1])/row['parameter'],
            **comparison(values,row['parameter'])))
    center = complex(*original['center'])
    for row in original['actual_source']:
        values = [split.chi_polar(row['lam'],*config,z=.005,center=center) for config in CONFIGS]
        reference = split.chi_parameter(row['lam'])[0]
        rows.append(dict(kind='actual_source',lam=row['lam'],z=.005,values=values,
            previous_finest_error=abs(values[-1]-row['values'][-1])/reference,
            **comparison(values,reference)))
    gates = dict(radial=max(max(r['radial']) for r in rows)<1e-5,
        angular=max(max(r['angular']) for r in rows)<1e-5,
        previous_finest=max(r['previous_finest_error'] for r in rows)<1e-12)
    paths = ['scripts/holographic_bulk_point_split_refinement.py',
        'tests/test_holographic_bulk_point_split_refinement.py',
        str(split.OUT.relative_to(ROOT)), 'scripts/holographic_bulk_point_split.py',
        'scripts/holographic_report_replay.py']
    return dict(schema='holographic-bulk-point-split-refinement-v1',
        status='postproduction independent-axis controls; original report unchanged',
        configs=[list(c) for c in CONFIGS],rows=rows,gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(separate_axes=True,source_cutoff_tested=False,metric_domain=False,entropy=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full independent-axis replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report retained')


if __name__ == '__main__':
    main()
