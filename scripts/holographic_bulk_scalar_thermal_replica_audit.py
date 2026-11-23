#!/usr/bin/env python3
"""Freeze provenance; no mathematical-proof or physical-completion verdict."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-scalar-thermal-replica-audit-20261030'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-scalar-transmission-audit-20261030/report-v1.json'
RESULT='docs/holographic_bulk_scalar_thermal_replica_results_20261030.md'
CANDIDATE='docs/holographic_bulk_scalar_thermal_replica_candidate_20261030.md'
REVIEWS=['docs/holographic_bulk_scalar_thermal_replica_review_20261030.md']
FRONTIER='docs/holographic_bulk_live_obligations_20261030.md'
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
        prior_642_hashes=len(prior['hashes'])==642 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        review_receipts=all(sha(p) in result for p in REVIEWS),
        candidate_receipt=sha(CANDIDATE) in result,
        candidate_read_receipt=sha(CANDIDATE) in (ROOT/REVIEWS[0]).read_text())
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(REVIEWS)|{PRIOR,RESULT,CANDIDATE,FRONTIER,
        str(Path(__file__).resolve().relative_to(ROOT))}
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as out:out.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report=dict(created_utc=datetime.now(timezone.utc).isoformat(),all_pass=True,
        gates=gates,hashes={p:sha(p) for p in sorted(paths)},snapshots=snapshots,
        scope='Integrity only. Canonical original scalar first-state coefficient and sign reviewed; shape and full order-G entropy incomplete.',
        canonical_thermal_replica_review_complete=True,
        canonical_single_source_transport_review_complete=True,
        canonical_first_state_coefficient_identified=True,
        original_positive_source_linear_coefficient_negative=True,
        full_gravitational_replica_source_transport_complete=False,
        actual_quantum_shape_force_computed=False,
        original_regulator_boundary_match_proved=False,
        physical_graviton_exchange_proved=False,physical_entropy_computed=False,
        full_goal_complete=False,new_physics_claim=False)
    with REPORT.open('x') as out:json.dump(report,out,indent=2);out.write('\n')
    print(json.dumps(dict(all_pass=True,hashes=len(paths),snapshots=len(snapshots)),indent=2))
    return 0
if __name__=='__main__':raise SystemExit(main())
