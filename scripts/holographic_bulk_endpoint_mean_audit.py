#!/usr/bin/env python3
"""Freeze endpoint evidence and verify bytes; no automated physics verdict."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-endpoint-mean-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-compact-sobolev-audit-20261028/report-v1.json'
PARENT='docs/holographic_bulk_endpoint_mean_argument_20261028.md'
CHECKS='data/derived/holographic-endpoint-mean-20261028/checks-v1.json'
RESULT='docs/holographic_bulk_endpoint_mean_results_20261028.md'
SEW='docs/holographic_bulk_scalar_replica_sewing_derivative_20261028.md'
SEW_REVIEW='docs/holographic_bulk_scalar_replica_sewing_parent_review_20261028.md'
SEW_CHECKS='data/derived/holographic-scalar-replica-sewing-20261028/checks-v1.json'
REVIEWS=['docs/holographic_bulk_endpoint_placement_review_20261028.md',
         'docs/holographic_bulk_endpoint_source_review_20261028.md']
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
       'docs/holographic_bulk_reconstruction_goal_20261001.md',
       'docs/holographic_bulk_physical_cycle_log_20261024.md']

def sha(p): return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def valid(items): return all((ROOT/p).is_file() and sha(p)==h for p,h in items.items())

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['freeze','verify'])
    if ap.parse_args().mode=='verify':
        record=json.loads(REPORT.read_text())
        gates={'recorded':record['all_pass'] and all(record['gates'].values()),
               'immutable_hashes':valid(record['hashes']),
               'snapshots':valid(record['snapshots'])}
        print(json.dumps({'all_pass':all(gates.values()),'gates':gates,
                          'hashes':len(record['hashes']),'snapshots':len(record['snapshots'])},indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists(): raise SystemExit('Refusing frozen overwrite')
    prior=json.loads((ROOT/PRIOR).read_text())
    checks=json.loads((ROOT/CHECKS).read_text())
    sewing=json.loads((ROOT/SEW_CHECKS).read_text())
    gates={'prior_recorded':prior['all_pass'] and all(prior['gates'].values()),
       'prior_353_hashes':len(prior['hashes'])==353 and valid(prior['hashes']),
       'prior_snapshots':valid(prior['snapshots']),
       'complementary_exact_read_receipts':all(sha(PARENT) in (ROOT/p).read_text() for p in REVIEWS),
       'seventeen_algebra_controls':len(checks['gates'])==17 and checks['all_pass'] and all(checks['gates'].values()),
       'check_inputs':valid(checks['input_sha256']),
       'ten_sewing_algebra_controls':len(sewing['gates'])==10 and sewing['all_pass'] and all(sewing['gates'].values()),
       'sewing_check_inputs':valid(sewing['source_sha256']),
       'sewing_review_receipt':sha(SEW) in (ROOT/SEW_REVIEW).read_text(),
       'results_exist':(ROOT/RESULT).is_file()}
    if not all(gates.values()): print(json.dumps(gates,indent=2)); return 1
    paths=set(prior['hashes'])|set(checks['input_sha256'])|set(REVIEWS)
    paths.update([PRIOR,PARENT,CHECKS,RESULT,str(Path(__file__).resolve().relative_to(ROOT))])
    paths.update(sewing['source_sha256'])
    paths.update([SEW,SEW_REVIEW,SEW_CHECKS])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists(): raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    record={'created_utc':datetime.now(timezone.utc).isoformat(),
       'all_pass':True,'gates':gates,
       'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
       'scope':'Conditional unchanged-word free-product direct endpoint mean, source pairing continuity and cutoff consequence; complementary internal reviews. Exact algebra and finite controls plus provenance do not establish the physical gravitational cut or replica equivalence.',
       'conditional_endpoint_mean_extension_reviewed':True,
       'fixed_background_scalar_sewing_form_reviewed':True,
       'replica_derivative_endpoint_metric_pairing_proved':False,
       'finite_algebra_and_adverse_controls_pass':True,
       'quantitative_cutoff_consequence_independently_reviewed':False,
       'full_endpoint_geodesic_quantum_rows_completed':False,
       'physical_gravitational_cut_constructed':False,
       'replica_sewing_equivalence_proved':False,
       'physical_selected_EL_computed':False,'physical_entropy_computed':False,
       'missing_single_real_scalar_matter_computed':False,
       'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2))
    return 0

if __name__=='__main__': raise SystemExit(main())
