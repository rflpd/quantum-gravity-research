#!/usr/bin/env python3
"""Freeze provenance; no mathematical-proof or physical-completion verdict."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-combined-shape-audit-20261030'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-weighted-physical-audit-20261030/report-v1.json'
RESULT='docs/holographic_bulk_combined_shape_results_20261030.md'
CANDIDATE='docs/holographic_bulk_weighted_shape_candidate_20261030.md'
REVIEWS=['docs/holographic_bulk_combined_sewing_review_20261030.md',
         'docs/holographic_bulk_cap_test_domain_review_20261030.md']
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
       'docs/holographic_bulk_reconstruction_goal_20261001.md',
       'docs/holographic_bulk_physical_cycle_log_20261024.md']
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def valid(items):return all((ROOT/p).is_file() and sha(p)==h for p,h in items.items())
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['freeze','verify']);mode=ap.parse_args().mode
    if mode=='verify':
        r=json.loads(REPORT.read_text())
        gates=dict(recorded=r['all_pass'] and all(r['gates'].values()),
                   immutable_hashes=valid(r['hashes']),snapshots=valid(r['snapshots']))
        print(json.dumps(dict(all_pass=all(gates.values()),gates=gates,
              hashes=len(r['hashes']),snapshots=len(r['snapshots'])),indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():raise SystemExit('Refusing frozen overwrite')
    prior=json.loads((ROOT/PRIOR).read_text());result=(ROOT/RESULT).read_text()
    gates=dict(prior_recorded=prior['all_pass'] and all(prior['gates'].values()),
        prior_618_hashes=len(prior['hashes'])==618 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        review_receipts=all(sha(p) in result for p in REVIEWS),
        candidate_receipt=sha(CANDIDATE) in result,
        candidate_read_receipt=sha(CANDIDATE) in (ROOT/REVIEWS[0]).read_text())
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(REVIEWS)|{PRIOR,RESULT,CANDIDATE,
        str(Path(__file__).resolve().relative_to(ROOT))}
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as out:out.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report=dict(created_utc=datetime.now(timezone.utc).isoformat(),all_pass=True,
        gates=gates,hashes={p:sha(p) for p in sorted(paths)},snapshots=snapshots,
        scope='Integrity only. Regulated combined identities reviewed; shape candidate independently unreviewed; physical comparison incomplete.',
        regulated_combined_identity_review_complete=True,
        actual_cap_domain_interface_review_complete=True,
        shape_independent_review_complete=False,
        original_regulator_boundary_match_proved=False,
        physical_graviton_exchange_proved=False,physical_entropy_computed=False,
        full_goal_complete=False,new_physics_claim=False)
    with REPORT.open('x') as out:json.dump(report,out,indent=2);out.write('\n')
    print(json.dumps(dict(all_pass=True,hashes=len(paths),snapshots=len(snapshots)),indent=2))
    return 0
if __name__=='__main__':raise SystemExit(main())
