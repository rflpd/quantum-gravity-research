#!/usr/bin/env python3
"""Verify provenance for compact/global analytic results, not their proofs."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-n2-compact-global-audit-20261030'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-n2-local-pairing-audit-20261030/report-v1.json'
RESULT='docs/holographic_bulk_n2_compact_global_results_20261030.md'
REVIEWS=['docs/holographic_bulk_n2_compact_pairing_review_20261030.md',
         'docs/holographic_bulk_n2_global_tail_pairing_review_20261030.md']
CANDIDATES=['docs/holographic_bulk_n2_global_pairing_gluing_candidate_20261030.md',
            'docs/holographic_bulk_n2_bottom_cancellation_candidate_20261030.md']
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
        prior_586_hashes=len(prior['hashes'])==586 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        final_review_receipts=all(sha(p) in result for p in REVIEWS),
        candidate_result_receipts=all(sha(p) in result for p in CANDIDATES),
        gluing_both_reviews=all(sha(CANDIDATES[0]) in (ROOT/p).read_text() for p in REVIEWS),
        bottom_review_receipt=sha(CANDIDATES[1]) in (ROOT/REVIEWS[1]).read_text())
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(REVIEWS)|set(CANDIDATES)|{
        PRIOR,RESULT,str(Path(__file__).resolve().relative_to(ROOT))}
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as handle:handle.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report=dict(created_utc=datetime.now(timezone.utc).isoformat(),all_pass=True,gates=gates,
        hashes={p:sha(p) for p in sorted(paths)},snapshots=snapshots,
        scope='Integrity only. Compact full-source pairing, conditional gluing and global scalar stress reviewed; exterior preparation remains open.',
        compact_actual_pairing_review_complete=True,conditional_gluing_review_complete=True,
        global_scalar_stress_review_complete=True,actual_exterior_preparation_proved=False,
        global_pairing_proved=False,physical_graviton_exchange_proved=False,
        physical_entropy_computed=False,coefficient_sign_certified=False,
        full_goal_complete=False,new_physics_claim=False)
    with REPORT.open('x') as handle:json.dump(report,handle,indent=2);handle.write('\n')
    print(json.dumps(dict(all_pass=True,hashes=len(paths),snapshots=len(snapshots)),indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
