#!/usr/bin/env python3
"""Refine the advanced-source quadrature without changing the frozen bridge."""

import argparse
import json
from pathlib import Path

import holographic_bulk_gauge_bridge as bridge

ROOT = bridge.ROOT
OUT = ROOT/'data/derived/holographic-bulk-gauge-bridge-v2/report.json'
CONFIGURATIONS = ((20, 6, 256, 64), (28, 8, 256, 64), (28, 8, 384, 64),
                  (20, 8, 512, 64), (28, 6, 512, 64), (28, 8, 512, 64),
                  (28, 8, 512, 96))


def make_report(workers=28):
    failed_path = bridge.OUT
    failed = json.loads(failed_path.read_text())
    if failed['all_gates_pass'] or failed['gates']['independent_refinements']:
        raise ValueError('Expected the retained v1 refinement failure')
    for path, digest in {**failed['provenance'], **failed['primary_receipts']}.items():
        if bridge.join.sha(ROOT/path) != digest:
            raise ValueError('Frozen v1 input changed: '+path)
    original = bridge.CONFIGURATIONS
    try:
        bridge.CONFIGURATIONS = CONFIGURATIONS
        report = bridge.make_report(workers)
    finally:
        bridge.CONFIGURATIONS = original
    report['schema'] = 'holographic-bulk-gauge-bridge-v2'
    report['retained_failure'] = dict(path=str(failed_path.relative_to(ROOT)),
        boundary_source_refinement=failed['refinements']['boundary']['advanced_source'])
    for path in (failed_path, ROOT/'scripts/holographic_bulk_gauge_bridge_refined.py',
                 ROOT/'tests/test_holographic_bulk_gauge_bridge_refined.py',
                 ROOT/'docs/holographic_bulk_gauge_bridge_refinement_20261004.md',
                 ROOT/'docs/holographic_bulk_spinning_review_20261004.md'):
        report['provenance'][str(path.relative_to(ROOT))] = bridge.join.sha(path)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=28)
    parser.add_argument('--report', type=Path, default=OUT)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    bridge.verify(report, json.loads(serialized))
    if args.verify:
        bridge.verify(json.loads(args.report.read_text()), report)
        print('Refined gauge bridge replay passed')
    else:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        with args.report.open('x') as handle:
            handle.write(serialized)
        print(args.report)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Refined gauge bridge failed; report retained')


if __name__ == '__main__':
    main()
