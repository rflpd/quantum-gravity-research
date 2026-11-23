#!/usr/bin/env python3
"""Freeze smooth scalar replica transport evidence; not a physics oracle."""
import argparse,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-smooth-replica-transport-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-replica-endpoint-domain-audit-20261028/report-v1.json'
PARENT='docs/holographic_bulk_smooth_replica_transport_argument_20261028.md'
REVIEW='docs/holographic_bulk_smooth_replica_transport_domain_review_20261028.md'
GEODESIC='docs/holographic_bulk_replica_geodesic_transport_review_20261028.md'
RESULT='docs/holographic_bulk_smooth_replica_transport_results_20261028.md'
CHECKS=['data/derived/holographic-smooth-replica-transport-20261028/checks-v1.json',
        'data/derived/holographic-replica-geodesic-transport-20261028/checks-v1.json']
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
       'prior_373_hashes':len(prior['hashes'])==373 and valid(prior['hashes']),
       'prior_snapshots':valid(prior['snapshots']),
       'exact_transport_read_receipt':sha(PARENT) in (ROOT/REVIEW).read_text(),
       'geodesic_parent_assessment_receipt':sha(GEODESIC) in (ROOT/RESULT).read_text(),
       'twelve_plus_ten_controls':all(len(r['gates'])==count and r['all_pass'] and all(r['gates'].values()) for r,count in zip(checks,[12,10])),
       'check_inputs':all(valid(r['input_sha256']) for r in checks)}
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])
    for r in checks:paths.update(r['input_sha256'])
    paths.update([PRIOR,PARENT,REVIEW,GEODESIC,RESULT,*CHECKS,str(Path(__file__).resolve().relative_to(ROOT))])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,
       'gates':gates,'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
       'scope':'Exact scalar smooth-replica source pushforward, actual-source H1 and fixed-density strong L2 derivative; separate continuum first-variation insertion for the original geodesic source, with unwrapped boundary response. Internal challenges and 22 algebra controls. Full finite-n geodesic family and physical gravitational/entropy result remain open.',
       'fixed_density_scalar_transport_derivative_reviewed':True,
       'actual_geodesic_continuum_first_variation_reviewed':True,
       'full_actual_geodesic_finite_n_family_proved':False,
       'metric_mixed_geodesic_replica_response_completed':False,
       'physical_gravitational_cut_constructed':False,
       'physical_selected_EL_computed':False,'physical_entropy_computed':False,
       'missing_single_real_scalar_matter_computed':False,
       'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2))
    return 0
if __name__=='__main__':raise SystemExit(main())
