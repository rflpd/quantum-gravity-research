#!/usr/bin/env python3
"""Freeze global-pairing provenance; hashes do not prove analytic claims."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-n2-global-pairing-audit-20261030'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-n2-compact-global-audit-20261030/report-v1.json'
RESULT='docs/holographic_bulk_n2_global_pairing_results_20261030.md'
REVIEWS=['docs/holographic_bulk_n2_exterior_geometry_review_20261030.md',
         'docs/holographic_bulk_n2_exterior_preparation_review_20261030.md']
SCALAR='docs/holographic_bulk_n2_exterior_scalar_candidate_20261030.md'
NEXT='docs/holographic_bulk_n2_seam_separation_candidate_20261030.md'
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
        prior_593_hashes=len(prior['hashes'])==593 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        final_review_receipts=all(sha(p) in result for p in REVIEWS),
        scalar_result_receipt=sha(SCALAR) in result,
        scalar_both_reviews=all(sha(SCALAR) in (ROOT/p).read_text() for p in REVIEWS),
        final_geometry_application_receipt=sha(REVIEWS[0]) in (ROOT/REVIEWS[1]).read_text(),
        next_scope_explicit='UNREVIEWED' in (ROOT/NEXT).read_text() and 'UNREVIEWED' in result)
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(REVIEWS)|{
        PRIOR,RESULT,SCALAR,NEXT,str(Path(__file__).resolve().relative_to(ROOT))}
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as handle:handle.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report=dict(created_utc=datetime.now(timezone.utc).isoformat(),all_pass=True,gates=gates,
        hashes={p:sha(p) for p in sorted(paths)},snapshots=snapshots,
        scope='Integrity only. Actual n=2 global full Euclidean pairing reviewed in coherent source/common heat classes. Physical state, seam-source extension and entropy remain open.',
        actual_exterior_preparation_review_complete=True,
        global_euclidean_pairing_review_complete=True,
        complete_source_Hminus1_proved=False,physical_seam_source_extension_proved=False,
        next_seam_candidate_reviewed=False,physical_graviton_exchange_proved=False,
        physical_entropy_computed=False,coefficient_sign_certified=False,
        full_goal_complete=False,new_physics_claim=False)
    with REPORT.open('x') as handle:json.dump(report,handle,indent=2);handle.write('\n')
    print(json.dumps(dict(all_pass=True,hashes=len(paths),snapshots=len(snapshots)),indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
