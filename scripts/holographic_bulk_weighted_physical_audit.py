#!/usr/bin/env python3
"""Freeze evidence and continuation snapshots; this does not verify proofs."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'data/derived/holographic-weighted-physical-audit-20261030'
REPORT = DEST / 'report-v1.json'
PRIOR = 'data/derived/holographic-n2-seam-audit-20261030/report-v1.json'
CANDIDATE = 'docs/holographic_bulk_n2_weighted_mean_candidate_20261030.md'
WEIGHTED = [
    'docs/holographic_bulk_n2_weighted_mean_review_20261030.md',
    'docs/holographic_bulk_n2_actual_edge_form_review_20261030.md',
]
PHYSICAL = [
    'docs/holographic_bulk_physical_leg_order_review_20261030.md',
    'docs/holographic_bulk_actual_continued_leg_review_20261030.md',
]
RESULTS = [
    'docs/holographic_bulk_n2_weighted_edge_results_20261030.md',
    'docs/holographic_bulk_physical_order_results_20261030.md',
]
HEADS = [
    'AGENT_HANDOFF.md', 'docs/RESEARCH_STATE.md',
    'docs/holographic_bulk_reconstruction_goal_20261001.md',
    'docs/holographic_bulk_physical_cycle_log_20261024.md',
]

def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()

def valid(items):
    return all((ROOT / p).is_file() and sha(p) == h for p, h in items.items())

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['freeze', 'verify'])
    args = parser.parse_args()
    if args.mode == 'verify':
        report = json.loads(REPORT.read_text())
        gates = dict(recorded=report['all_pass'] and all(report['gates'].values()),
                     immutable_hashes=valid(report['hashes']),
                     snapshots=valid(report['snapshots']))
        print(json.dumps(dict(all_pass=all(gates.values()), gates=gates,
                              hashes=len(report['hashes']),
                              snapshots=len(report['snapshots'])), indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():
        raise SystemExit('Refusing frozen overwrite')
    prior = json.loads((ROOT / PRIOR).read_text())
    weighted_result = (ROOT / RESULTS[0]).read_text()
    physical_result = (ROOT / RESULTS[1]).read_text()
    gates = dict(
        prior_recorded=prior['all_pass'] and all(prior['gates'].values()),
        prior_609_hashes=len(prior['hashes']) == 609 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        weighted_final_receipts=all(sha(p) in weighted_result for p in WEIGHTED),
        weighted_candidate_receipt=sha(CANDIDATE) in weighted_result,
        weighted_review_receipt=sha(CANDIDATE) in (ROOT / WEIGHTED[0]).read_text(),
        physical_final_receipts=all(sha(p) in physical_result for p in PHYSICAL),
    )
    if not all(gates.values()):
        print(json.dumps(gates, indent=2))
        return 1
    paths = set(prior['hashes']) | set(WEIGHTED + PHYSICAL + RESULTS) | {
        PRIOR, CANDIDATE, str(Path(__file__).resolve().relative_to(ROOT))}
    snapshots = {}
    for name in HEADS:
        dest = DEST / 'snapshot-v1' / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open('xb') as handle:
            handle.write((ROOT / name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))] = sha(dest)
    report = dict(created_utc=datetime.now(timezone.utc).isoformat(),
        all_pass=True, gates=gates,
        hashes={p: sha(p) for p in sorted(paths)}, snapshots=snapshots,
        scope='File integrity and receipt linkage only, not mathematical proof, physical validation, or novelty.',
        weighted_auxiliary_mean_review_complete=True,
        fixed_face_auxiliary_forms_review_complete=True,
        physical_order_review_complete=True,
        actual_continued_leg_domain_proved=False,
        physical_graviton_exchange_proved=False,
        physical_entropy_computed=False,
        full_goal_complete=False, new_physics_claim=False)
    with REPORT.open('x') as handle:
        json.dump(report, handle, indent=2)
        handle.write('\n')
    print(json.dumps(dict(all_pass=True, hashes=len(paths),
                          snapshots=len(snapshots)), indent=2))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
