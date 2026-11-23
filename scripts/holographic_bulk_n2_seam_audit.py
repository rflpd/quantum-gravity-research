#!/usr/bin/env python3
"""Freeze seam/trace provenance and exact controls; not an analytic proof checker."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-n2-seam-audit-20261030'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-n2-global-pairing-audit-20261030/report-v1.json'
RESULT='docs/holographic_bulk_n2_seam_results_20261030.md'
REVIEWS=['docs/holographic_bulk_n2_seam_geometry_review_20261030.md',
         'docs/holographic_bulk_n2_rough_seam_review_20261030.md']
CANDIDATES=['docs/holographic_bulk_n2_rough_seam_candidate_20261030.md',
            'docs/holographic_bulk_n2_seam_collar_candidate_20261030.md']
GEOMETRY='docs/holographic_bulk_n2_seam_separation_candidate_20261030.md'
CHECK='data/derived/holographic-n2-seam-geometry-20261030/controls-v1.json'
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
    check=json.loads((ROOT/CHECK).read_text())
    gates=dict(prior_recorded=prior['all_pass'] and all(prior['gates'].values()),
        prior_600_hashes=len(prior['hashes'])==600 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        final_review_receipts=all(sha(p) in result for p in REVIEWS),
        candidate_result_receipts=all(sha(p) in result for p in CANDIDATES),
        operator_candidate_receipts=all(sha(p) in (ROOT/REVIEWS[1]).read_text() for p in CANDIDATES),
        final_geometry_application_receipt=sha(REVIEWS[0]) in (ROOT/REVIEWS[1]).read_text(),
        geometry_candidate_receipt=sha(GEOMETRY) in (ROOT/REVIEWS[0]).read_text(),
        control_inputs=valid(check['input_sha256']),
        ten_exact_controls=check['all_pass'] and check['exit_code']==0 and len(check['controls'])==10 and all(v=='0' for v in check['controls'].values()))
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(REVIEWS)|set(CANDIDATES)|set(check['input_sha256'])|{
        PRIOR,RESULT,GEOMETRY,CHECK,str(Path(__file__).resolve().relative_to(ROOT))}
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as handle:handle.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report=dict(created_utc=datetime.now(timezone.utc).isoformat(),all_pass=True,gates=gates,
        hashes={p:sha(p) for p in sorted(paths)},snapshots=snapshots,
        scope='Integrity and exact algebra only. Original n=2 auxiliary rough-source seam identity and unweighted deterministic mean traces reviewed; physical state and canonical edge/joint value remain open.',
        whole_preparation_seam_gap_review_complete=True,
        auxiliary_rough_seam_identity_review_complete=True,
        induced_face_source_review_complete=True,unweighted_auxiliary_mean_traces_review_complete=True,
        generic_B_RT_trace_exists=False,combined_canonical_edge_joint_proved=False,
        physical_state_identified=False,physical_graviton_exchange_proved=False,
        physical_entropy_computed=False,full_goal_complete=False,new_physics_claim=False)
    with REPORT.open('x') as handle:json.dump(report,handle,indent=2);handle.write('\n')
    print(json.dumps(dict(all_pass=True,hashes=len(paths),snapshots=len(snapshots)),indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
