#!/usr/bin/env python3
"""Freeze reviewed mixed replica source-coefficient evidence and provenance."""
import argparse,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-metric-mixed-replica-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-finite-replica-family-audit-20261028/report-v1.json'
PARENT='docs/holographic_bulk_metric_mixed_replica_argument_20261028.md'
LEG='docs/holographic_bulk_metric_mixed_leg_argument_20261028.md'
GEOMETRY='docs/holographic_bulk_fg_metric_mixed_geodesic_review_20261028.md'
SOURCE='docs/holographic_bulk_metric_mixed_source_domain_review_20261028.md'
RESULT='docs/holographic_bulk_metric_mixed_replica_results_20261028.md'
CHECK='data/derived/holographic-metric-mixed-replica-20261028/checks-v1.json'
PROFILE='scripts/holographic_bulk_collar_smear_transport.py'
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
      'prior_395_hashes':len(prior['hashes'])==395 and valid(prior['hashes']),
      'prior_snapshots':valid(prior['snapshots']),
      'parent_receipts':all(sha(PARENT) in (ROOT/p).read_text() for p in (GEOMETRY,SOURCE)),
      'corrected_leg_receipts':all(sha(LEG) in (ROOT/p).read_text() for p in (GEOMETRY,SOURCE)),
      'integrator_final_review_receipts':all(sha(p) in (ROOT/RESULT).read_text() for p in (GEOMETRY,SOURCE)),
      'twelve_controls':len(check['gates'])==12 and check['all_pass'] and all(check['gates'].values()),
      'check_inputs':valid(check['input_sha256'])}
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(check['input_sha256'])
    paths.update([PRIOR,PARENT,LEG,GEOMETRY,SOURCE,RESULT,CHECK,PROFILE,str(Path(__file__).resolve().relative_to(ROOT))])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    r={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,'gates':gates,'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
       'scope':'Actual finite-FG direct geodesic metric row, strong mixed source derivative for an explicit smooth metric class, and actual scalar-closed coefficient replica derivative extended to the actual cap in the fixed reference word/window/tensor pairing. Complementary internal source and geometry/potential reviews; not external review or complete physical mixed response.',
       'actual_smooth_metric_mixed_source_derivative_reviewed':True,
       'actual_direct_row_coefficient_cap_derivative_reviewed':True,
       'original_radial_profile_retained':True,
       'full_moving_metric_window_cut_derivative_completed':False,
       'full_ordered_metric_mixed_state_action_response_completed':False,
       'physical_gravitational_cut_constructed':False,
       'physical_selected_EL_computed':False,'physical_entropy_computed':False,
       'missing_single_real_scalar_matter_computed':False,
       'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
