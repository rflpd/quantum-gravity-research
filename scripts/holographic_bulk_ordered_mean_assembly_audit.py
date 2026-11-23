#!/usr/bin/env python3
"""Freeze scoped evidence for ordered components and physical-kernel target."""
import argparse, hashlib, json
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-ordered-mean-assembly-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-local-replica-cap-audit-20261028/report-v1.json'
PARENT='docs/holographic_bulk_ordered_mean_assembly_20261028.md'
REVIEWS=['docs/holographic_bulk_physical_cut_gap_review_20261028.md',
         'docs/holographic_bulk_replica_matter_source_review_20261028.md']
RESULT='docs/holographic_bulk_ordered_mean_assembly_results_20261028.md'
CHECKS=['data/derived/holographic-ordered-mean-20261028/checks-v1.json',
        'data/derived/holographic-constraint-contact-20261028/checks-v1.json']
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
    checks=[json.loads((ROOT/p).read_text()) for p in CHECKS]
    gates={'prior_recorded':prior['all_pass'] and all(prior['gates'].values()),
           'prior_454_hashes':len(prior['hashes'])==454 and valid(prior['hashes']),
           'prior_snapshots':valid(prior['snapshots']),
           'scoped_receipts':all(sha(PARENT) in (ROOT/p).read_text() for p in REVIEWS),
           'integrator_final_receipts':all(sha(p) in (ROOT/RESULT).read_text() for p in [PARENT,*REVIEWS]),
           'ten_and_seven_controls':all(len(c['gates'])==k and c['all_pass'] and all(c['gates'].values()) for c,k in zip(checks,[10,7])),
           'check_inputs':all(valid(c['input_sha256']) for c in checks)}
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])
    for c in checks:paths.update(c['input_sha256'])
    paths.update([PRIOR,PARENT,*REVIEWS,RESULT,*CHECKS,str(Path(__file__).resolve().relative_to(ROOT))])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,
            'gates':gates,'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
            'scope':'Integrity/provenance only. Scoped auxiliary moving-source/minimal-action derivatives, finite normalized mean algebra with ordered-slot qualifications, and compact constrained contact diagnostic. Physical-kernel and full entropy identification remain open.',
            'moving_scalar_source_derivative_reviewed':True,
            'auxiliary_minimal_action_and_direct_row_derivative_composed':True,
            'finite_normalized_mean_algebra_reviewed_with_qualifications':True,
            'compact_constraint_contact_identity_reviewed':True,
            'whole_physical_reflection_positivity_proved':False,
            'physical_gravitational_cut_constructed':False,
            'physical_selected_EL_computed':False,'physical_entropy_computed':False,
            'missing_single_real_scalar_matter_computed':False,
            'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
