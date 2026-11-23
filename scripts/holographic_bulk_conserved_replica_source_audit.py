#!/usr/bin/env python3
"""Freeze provenance for the conserved-source and chart-domain checkpoint."""
import argparse, hashlib, json
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-conserved-replica-source-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-transport-mean-row-audit-20261028/report-v1.json'
PARENT='docs/holographic_bulk_conserved_replica_source_argument_20261028.md'
WARD='docs/holographic_bulk_transported_source_ward_review_20261028.md'
DOMAIN='docs/holographic_bulk_replica_source_chart_domain_review_20261028.md'
RESULT='docs/holographic_bulk_conserved_replica_source_results_20261028.md'
CHECK='data/derived/holographic-conserved-replica-source-20261028/checks-v1.json'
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
    prior=json.loads((ROOT/PRIOR).read_text());check=json.loads((ROOT/CHECK).read_text())
    gates={'prior_recorded':prior['all_pass'] and all(prior['gates'].values()),
      'prior_421_hashes':len(prior['hashes'])==421 and valid(prior['hashes']),
      'prior_snapshots':valid(prior['snapshots']),
      'integrator_final_receipts':all(sha(p) in (ROOT/RESULT).read_text() for p in (PARENT,WARD,DOMAIN)),
      'twelve_controls':len(check['gates'])==12 and check['all_pass'] and all(check['gates'].values()),
      'check_inputs':valid(check['input_sha256'])}
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(check['input_sha256'])
    paths.update([PRIOR,PARENT,WARD,DOMAIN,RESULT,CHECK,str(Path(__file__).resolve().relative_to(ROOT))])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    r={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,'gates':gates,
       'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
       'scope':'Integrity/provenance only. Scoped internal Ward review of the actual conserved Euclidean source and its local tangent; separate finite-family chart review proves affected-bank r^-5 scalar tails and failure of Gaussian spatial source bounds. No global inverse or prepared-cap derivative follows from these receipts.',
       'actual_conserved_source_local_tangent_reviewed':True,
       'finite_family_gaussian_spatial_domain_obstruction_reviewed':True,
       'global_complete_source_strong_secant_completed':False,
       'varying_prepared_b_cap_response_completed':False,
       'physical_gravitational_cut_constructed':False,
       'physical_selected_EL_computed':False,'physical_entropy_computed':False,
       'missing_single_real_scalar_matter_computed':False,
       'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
