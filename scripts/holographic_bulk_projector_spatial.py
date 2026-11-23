#!/usr/bin/env python3
"""Final independent spatial control for the finite original projector flux."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import holographic_bulk_projector_source as source
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-projector-spatial-v1/report.json'
REFERENCE = ROOT/'data/derived/holographic-bulk-projector-source-v1/report.json'


def make_report(workers=16):
    if not 1 <= workers <= 32:
        raise ValueError('Require 1 to 32 workers')
    with ProcessPoolExecutor(max_workers=workers) as pool:
        cache = source.prepare_cache(40,pool)
        print('cap cache regenerated; fold order40',flush=True)
        rows = []
        for probe_order in (1024,1536):
            row = source.evaluate(cache,40,probe_order,pool)
            rows.append(row)
            print('fold/probe',40,probe_order,'errors',row['errors'],flush=True)
    reference = json.loads(REFERENCE.read_text())['rows'][-1]
    finest = rows[-1]
    scale = max(abs(source.base.unpack(finest['volume'])),
                abs(source.base.unpack(finest['face_sums'])[0]),1e-20)
    changes = dict(fold=source.differences(reference,rows[0],scale),
                   probe=source.differences(rows[0],rows[1],scale))
    uncertainty = max(*finest['errors'].values(),*(r['aggregate'] for r in changes.values()),
                      *(r['max_face'] for r in changes.values()))
    gates = dict(original_stokes=finest['errors']['stokes'] < 1e-4,
        original_green=finest['errors']['green'] < 1e-4,
        independent_probe=max(changes['probe']['aggregate'],changes['probe']['max_face']) < 1e-4,
        fold_refinement=max(changes['fold']['aggregate'],changes['fold']['max_face']) < 1e-4,
        projector_resolved=finest['projector_fraction'] > 10*uncertainty and finest['omission'] > 10*uncertainty,
        all_faces=all(len(row['faces']) == 6 for row in rows))
    paths = ['scripts/holographic_bulk_projector_spatial.py',
        'docs/holographic_bulk_projector_spatial_protocol_20261009.md',
        'scripts/holographic_bulk_projector_source.py','scripts/holographic_bulk_projector_pairing.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-projector-source-v1/report.json']
    return dict(schema='holographic-bulk-projector-spatial-v1',rows=rows,refinements=changes,
        observed_relative_uncertainty=uncertainty,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(same_finite_original_regions=True,independent_spatial_control=True,
            independent_probe_control=True,prepared_source_error_separately_bounded=False,
            original_second_leg_closed=False,removed_cutoffs=False,
            selected_entropy=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--workers',type=int,default=16)
    args = parser.parse_args()
    report = make_report(args.workers)
    payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full final spatial-control replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()
