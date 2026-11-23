#!/usr/bin/env python3
"""Freeze provenance for the focal obstruction; integrity is not proof checking."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT/'data/derived/holographic-integer-focal-audit-20261030'
REPORT = DEST/'report-v1.json'
PRIOR = 'data/derived/holographic-replica-atlas-audit-20261030/report-v1.json'
REVIEWS = ['docs/holographic_bulk_integer_focal_review_20261030.md',
           'docs/holographic_bulk_caustic_source_feasibility_review_20261030.md']
RESULT = 'docs/holographic_bulk_integer_focal_results_20261030.md'
CHECK = 'data/derived/holographic-integer-focal-20261030/checks-v1.json'
HEADS = ['AGENT_HANDOFF.md', 'docs/RESEARCH_STATE.md',
         'docs/holographic_bulk_reconstruction_goal_20261001.md',
         'docs/holographic_bulk_physical_cycle_log_20261024.md']


def sha(p):
    return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()


def valid(items):
    return all((ROOT/p).is_file() and sha(p) == h for p, h in items.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['freeze', 'verify'])
    mode = parser.parse_args().mode
    if mode == 'verify':
        report = json.loads(REPORT.read_text())
        gates = dict(recorded=report['all_pass'] and all(report['gates'].values()),
                     immutable_hashes=valid(report['hashes']), snapshots=valid(report['snapshots']))
        print(json.dumps(dict(all_pass=all(gates.values()), gates=gates,
                              hashes=len(report['hashes']), snapshots=len(report['snapshots'])), indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():
        raise SystemExit('Refusing frozen overwrite')
    prior = json.loads((ROOT/PRIOR).read_text())
    check = json.loads((ROOT/CHECK).read_text())
    gates = dict(prior_recorded=prior['all_pass'] and all(prior['gates'].values()),
        prior_516_hashes=len(prior['hashes']) == 516 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        review_receipts=all(sha(p) in (ROOT/RESULT).read_text() for p in REVIEWS),
        seven_witness_controls=len(check['gates']) == 7 and check['all_pass'] and all(check['gates'].values()),
        check_inputs=valid(check['input_sha256']))
    if not all(gates.values()):
        print(json.dumps(gates, indent=2))
        return 1
    paths = set(prior['hashes']) | set(check['input_sha256']) | set(REVIEWS) | {
        PRIOR, RESULT, CHECK, str(Path(__file__).resolve().relative_to(ROOT))}
    snapshots = {}
    for name in HEADS:
        dest = DEST/'snapshot-v1'/name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open('xb') as handle:
            handle.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))] = sha(dest)
    report = dict(created_utc=datetime.now(timezone.utc).isoformat(), all_pass=True,
        gates=gates, hashes={p: sha(p) for p in sorted(paths)}, snapshots=snapshots,
        scope='Integrity only. Actual n=2 inverse-coordinate obstruction; scoped internal assessment of a faithful forward source. No full metric-dual bound or physical entropy result.',
        integer_global_source_inverse_rejected=True,
        scalar_state_invalidity_claim=False, full_metric_dual_bounded=False,
        physical_selected_EL_computed=False, physical_entropy_computed=False,
        missing_single_real_scalar_matter_computed=False,
        full_goal_complete=False, new_physics_claim=False)
    with REPORT.open('x') as handle:
        json.dump(report, handle, indent=2)
        handle.write('\n')
    print(json.dumps(dict(all_pass=True, hashes=len(paths), snapshots=len(snapshots)), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
