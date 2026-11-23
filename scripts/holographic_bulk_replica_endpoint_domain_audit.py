#!/usr/bin/env python3
"""Freeze replica endpoint domain evidence; integrity is not analytic proof."""
import argparse,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-replica-endpoint-domain-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-endpoint-mean-audit-20261028/report-v1.json'
PARENT='docs/holographic_bulk_replica_endpoint_domain_argument_20261028.md'
REVIEW='docs/holographic_bulk_replica_endpoint_pullback_review_20261028.md'
RESULT='docs/holographic_bulk_replica_endpoint_domain_results_20261028.md'
CANDIDATE='docs/holographic_bulk_smooth_replica_transport_candidate_20261028.md'
CHECKS='data/derived/holographic-replica-endpoint-domain-20261028/checks-v1.json'
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
       'docs/holographic_bulk_reconstruction_goal_20261001.md',
       'docs/holographic_bulk_physical_cycle_log_20261024.md']
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def valid(items):return all((ROOT/p).is_file() and sha(p)==h for p,h in items.items())
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['freeze','verify'])
    if ap.parse_args().mode=='verify':
        r=json.loads(REPORT.read_text())
        gates={'recorded':r['all_pass'] and all(r['gates'].values()),
               'immutable_hashes':valid(r['hashes']),'snapshots':valid(r['snapshots'])}
        print(json.dumps({'all_pass':all(gates.values()),'gates':gates,
                          'hashes':len(r['hashes']),'snapshots':len(r['snapshots'])},indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():raise SystemExit('Refusing frozen overwrite')
    prior=json.loads((ROOT/PRIOR).read_text());checks=json.loads((ROOT/CHECKS).read_text())
    gates={'prior_recorded':prior['all_pass'] and all(prior['gates'].values()),
           'prior_365_hashes':len(prior['hashes'])==365 and valid(prior['hashes']),
           'prior_snapshots':valid(prior['snapshots']),
           'exact_parent_read_receipt':sha(PARENT) in (ROOT/REVIEW).read_text(),
           'twelve_algebra_controls':len(checks['gates'])==12 and checks['all_pass'] and all(checks['gates'].values()),
           'check_inputs':valid(checks['input_sha256']),
           'results_exist':(ROOT/RESULT).is_file(),
           'next_candidate_labelled_unreviewed':'UNREVIEWED' in (ROOT/CANDIDATE).read_text()}
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(checks['input_sha256'])
    paths.update([PRIOR,PARENT,REVIEW,RESULT,CANDIDATE,CHECKS,str(Path(__file__).resolve().relative_to(ROOT))])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,
       'gates':gates,'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
       'scope':'Fixed-background scalar replica derivative of the endpoint P slot against the actual cap, optical C3 secants, coordinate Gaussian bounds and N_EP exhaustion. Internal challenge and exact algebra controls, not a full gravitational/replica theorem. Next smooth-replica transport candidate is preserved as unreviewed.',
       'replica_P_slot_metric_pairing_reviewed':True,
       'replica_P_slot_strong_derivative_reviewed':True,
       'complete_endpoint_row_replica_derivative_computed':False,
       'smooth_replica_transport_candidate_reviewed':False,
       'bulk_dotK_metric_pairing_proved':False,
       'physical_gravitational_cut_constructed':False,
       'physical_selected_EL_computed':False,'physical_entropy_computed':False,
       'missing_single_real_scalar_matter_computed':False,
       'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2))
    return 0
if __name__=='__main__':raise SystemExit(main())
