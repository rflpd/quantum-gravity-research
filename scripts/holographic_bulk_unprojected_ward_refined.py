#!/usr/bin/env python3
"""Small independent quadrature refinement of the compact Ward test."""

import argparse
import json

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_unprojected_ward as base
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-unprojected-ward-v2/report.json'


def make_report():
    old = base.GRIDS
    try:
        base.GRIDS = ((96, 512), (128, 512), (192, 512), (256, 512), (256, 768))
        report = base.make_report()
    finally:
        base.GRIDS = old
    report['schema'] = 'holographic-bulk-unprojected-ward-v2'
    paths = ['scripts/holographic_bulk_unprojected_ward_refined.py',
        'tests/test_holographic_bulk_unprojected_ward_refined.py',
        'docs/holographic_bulk_unprojected_ward_refined_protocol_20261004.md',
        'data/derived/holographic-bulk-unprojected-ward-v1/report.json']
    report['provenance'].update({p: sha(ROOT/p) for p in paths})
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full refined compact Ward replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()
