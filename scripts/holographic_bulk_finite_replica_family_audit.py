#!/usr/bin/env python3
"""Freeze reviewed finite-replica scalar-family evidence; not a physics oracle."""
import argparse,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-finite-replica-family-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-smooth-replica-transport-audit-20261028/report-v1.json'
PARENT='docs/holographic_bulk_finite_replica_family_argument_20261028.md'
GEOMETRY='docs/holographic_bulk_replica_normalized_embedding_review_20261028.md'
SOURCE='docs/holographic_bulk_finite_replica_source_family_review_20261028.md'
LOCAL='docs/holographic_bulk_finite_replica_fg_geometry_review_20261028.md'
RESULT='docs/holographic_bulk_finite_replica_family_results_20261028.md'
CHECK='data/derived/holographic-finite-replica-family-20261028/checks-v1.json'
RETRIEVAL='data/derived/holographic-finite-replica-geometry-20261028/sources/retrieval-v1.json'
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md','docs/holographic_bulk_reconstruction_goal_20261001.md','docs/holographic_bulk_physical_cycle_log_20261024.md']
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def valid(items):return all((ROOT/p).is_file() and sha(p)==h for p,h in items.items())
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=['freeze','verify'])
    if ap.parse_args().mode=='verify':
        r=json.loads(REPORT.read_text())
        gates={'recorded':r['all_pass'] and all(r['gates'].values()),'immutable_hashes':valid(r['hashes']),'snapshots':valid(r['snapshots'])}
        print(json.dumps({'all_pass':all(gates.values()),'gates':gates,'hashes':len(r['hashes']),'snapshots':len(r['snapshots'])},indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():raise SystemExit('Refusing frozen overwrite')
    prior=json.loads((ROOT/PRIOR).read_text());check=json.loads((ROOT/CHECK).read_text());source=json.loads((ROOT/RETRIEVAL).read_text())
    gates={'prior_recorded':prior['all_pass'] and all(prior['gates'].values()),
      'prior_383_hashes':len(prior['hashes'])==383 and valid(prior['hashes']),
      'prior_snapshots':valid(prior['snapshots']),
      'geometry_read_receipt':sha(PARENT) in (ROOT/GEOMETRY).read_text(),
      'source_read_receipt':sha(PARENT) in (ROOT/SOURCE).read_text(),
      'parent_review_receipts':all(sha(p) in (ROOT/RESULT).read_text() for p in [LOCAL,GEOMETRY,SOURCE]),
      'fourteen_algebra_controls':len(check['gates'])==14 and check['all_pass'] and all(check['gates'].values()),
      'check_inputs':valid(check['input_sha256']),
      'archived_primary':valid(source['hashes'])}
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(check['input_sha256'])|set(source['hashes'])
    paths.update([PRIOR,PARENT,GEOMETRY,SOURCE,LOCAL,RESULT,CHECK,RETRIEVAL,str(Path(__file__).resolve().relative_to(ROOT))])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    r={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,'gates':gates,'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
       'scope':'Actual finite replica boundary-normal scalar source family on the original gapped Gaussian banks, near n=1; common target-isometry normalization, global injectivity, weighted strong first derivative, covariance and old first-variation agreement. Complementary INTERNAL reviews; no external peer review or physical entropy result.',
       'actual_scalar_geodesic_finite_n_family_reviewed':True,
       'actual_scalar_covariance_first_derivative_reviewed':True,
       'optimal_n_interval_computed':False,
       'metric_mixed_geodesic_replica_response_completed':False,
       'physical_gravitational_cut_constructed':False,
       'physical_selected_EL_computed':False,'physical_entropy_computed':False,
       'missing_single_real_scalar_matter_computed':False,
       'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
