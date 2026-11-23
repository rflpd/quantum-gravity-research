#!/usr/bin/env python3
"""Freeze and verify lift-closure provenance; hashes do not prove mathematics."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-lift-closure-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-boundary-completion-audit-20261026/report-v1.json'
PARENT='docs/holographic_bulk_lift_closure_argument_20261028.md'
REVIEW='docs/holographic_bulk_lift_closure_review_20261028.md'
RESULT='docs/holographic_bulk_lift_closure_results_20261028.md'
CHECKS='data/derived/holographic-lift-closure-20261028/checks-v1.json'
PAUSE='data/derived/holographic-remaining-lifts-20261026/pause-checkpoint-v1.json'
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
    prior=json.loads((ROOT/PRIOR).read_text())
    pause=json.loads((ROOT/PAUSE).read_text())
    checks=json.loads((ROOT/CHECKS).read_text())
    review=(ROOT/REVIEW).read_text()
    gates={'prior_recorded':prior['all_pass'] and all(prior['gates'].values()),
           'prior_323_hashes':len(prior['hashes'])==323 and valid(prior['hashes']),
           'prior_snapshots':valid(prior['snapshots']),
           'prior_links':all((ROOT/x['resolved']).is_file() for x in prior['links']),
           'paused_work_preserved':valid(pause['hashes']),
           'new_algebra_checks':checks['all_pass'] and all(checks['gates'].values()),
           'algebra_inputs':valid(checks['input_sha256']),
           'review_receipt':sha(PARENT) in review,
           'results_present':(ROOT/RESULT).is_file()}
    if not all(gates.values()):
        print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(pause['hashes'])|set(checks['input_sha256'])
    paths.update([PRIOR,PAUSE,PARENT,REVIEW,RESULT,CHECKS,
                  str(Path(__file__).resolve().relative_to(ROOT))])
    paths.update(str(p.relative_to(ROOT)) for p in
                 (ROOT/'data/derived/holographic-lift-closure-20261028/sources').iterdir() if p.is_file())
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():raise SystemExit('Refusing snapshot overwrite '+name)
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    r={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,
       'gates':gates,'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
       'scope':'Reviewed finite spectral boundary bound and gamma original-kernel identification/L6 tail. Chiral/full-trace and source-preserving TD8 assembly are derived in the parent but their final independent audit remains partial. One internal review, not external peer review. Integrity gates are not analytic proof or novelty audit.',
       'gamma_boundary_and_kernel_identification_reviewed':True,
       'chiral_full_trace_assembly_derived_pending_final_review':True,
       'actual_source_tail_condition_TD8_final_review_complete':False,
       'actual_compact_interaction_estimate_proved':False,
       'actual_full_cap_membership_proved':False,
       'physical_selected_EL_computed':False,'physical_entropy_computed':False,
       'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2))
    return 0
if __name__=='__main__':raise SystemExit(main())
