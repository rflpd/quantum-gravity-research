#!/usr/bin/env python3
"""Freeze/verify compact Sobolev evidence; integrity is not a physics test."""
import argparse,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-compact-sobolev-audit-20261028'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-lift-closure-audit-20261028/report-v1.json'
PARENT='docs/holographic_bulk_compact_sobolev_argument_20261028.md'
CHECKS='data/derived/holographic-compact-sobolev-20261028/checks-v1.json'
RESULT='docs/holographic_bulk_compact_sobolev_results_20261028.md'
ASSEMBLY='docs/holographic_bulk_lift_assembly_final_review_20261028.md'
REVIEWS=['docs/holographic_bulk_angular_sobolev_review_20261028.md',
         'docs/holographic_bulk_compact_metric_bridge_review_20261028.md']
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
    comp=json.loads((ROOT/CHECKS).read_text())
    sources=ROOT/'data/derived/holographic-compact-sobolev-20261028/sources'
    retrieval=json.loads((sources/'retrieval-v1.json').read_text())
    gates={'prior_recorded':prior['all_pass'] and all(prior['gates'].values()),
           'prior_341_hashes':len(prior['hashes'])==341 and valid(prior['hashes']),
           'prior_snapshots':valid(prior['snapshots']),
           'assembly_read_receipt':sha('docs/holographic_bulk_lift_closure_argument_20261028.md') in (ROOT/ASSEMBLY).read_text(),
           'complementary_review_receipts':all(sha(PARENT) in (ROOT/p).read_text() for p in REVIEWS),
           'exact_checks':comp['all_pass'] and all(comp['gates'].values()),
           'check_inputs':valid(comp['input_sha256']),
           'primary_source_hashes':valid(retrieval['hashes']),
           'results_exist':(ROOT/RESULT).is_file()}
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(comp['input_sha256'])|set(REVIEWS)
    paths.update([PRIOR,PARENT,CHECKS,RESULT,ASSEMBLY,str(Path(__file__).resolve().relative_to(ROOT))])
    paths.update(str(p.relative_to(ROOT)) for p in sources.iterdir() if p.is_file())
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():raise SystemExit('Refusing snapshot overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,
       'gates':gates,'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
       'scope':'Final TD8 tail assembly; averaged angular source Hs below1/2; fractional Hardy and compact Lq stress continuity; geometric bridge and actual assembled Gaussian matter-vertex extension. Complementary internal reviews, not external peer review. Integrity gates do not establish analytic truth or novelty.',
       'actual_source_tail_TD8_final_review_complete':True,
       'actual_compact_matter_vertex_continuity_proved':True,
       'actual_assembled_matter_vertex_extension_proved':True,
       'endpoint_geodesic_rows_completed':False,'full_gravitational_surface_ledger_completed':False,
       'physical_selected_EL_computed':False,'physical_entropy_computed':False,
       'missing_single_real_scalar_matter_computed':False,
       'full_goal_complete':False,'new_physics_claim':False}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2))
    return 0
if __name__=='__main__':raise SystemExit(main())
