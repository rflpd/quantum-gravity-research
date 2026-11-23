#!/usr/bin/env python3
"""Freeze/verify provenance for the replica atlas checkpoint; not a proof checker."""
import argparse,hashlib,json
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-replica-atlas-audit-20261030'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-replica-form-audit-20261030/report-v1.json'
SP='docs/holographic_bulk_replica_atlas_candidate_20261030.md'
SPR='docs/holographic_bulk_replica_atlas_review_20261030.md'
NF='docs/holographic_bulk_replica_atlas_candidate_20261030.md'
LFR='docs/holographic_bulk_replica_source_naturality_review_20261030.md'
RESULT='docs/holographic_bulk_replica_atlas_results_20261030.md'
CHECK='data/derived/holographic-replica-atlas-20261030/checks-v1.json'
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md','docs/holographic_bulk_reconstruction_goal_20261001.md','docs/holographic_bulk_physical_cycle_log_20261024.md']
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def valid(items):return all((ROOT/p).is_file() and sha(p)==h for p,h in items.items())
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=['freeze','verify']);mode=ap.parse_args().mode
 if mode=='verify':
  r=json.loads(REPORT.read_text())
  gates={'recorded':r['all_pass'] and all(r['gates'].values()),'immutable_hashes':valid(r['hashes']),'snapshots':valid(r['snapshots'])}
  print(json.dumps({'all_pass':all(gates.values()),'gates':gates,'hashes':len(r['hashes']),'snapshots':len(r['snapshots'])},indent=2))
  return 0 if all(gates.values()) else 1
 if REPORT.exists():raise SystemExit('Refusing frozen overwrite')
 prior=json.loads((ROOT/PRIOR).read_text());check=json.loads((ROOT/CHECK).read_text())
 gates={'prior_recorded':prior['all_pass'] and all(prior['gates'].values()),
  'prior_508_hashes':len(prior['hashes'])==508 and valid(prior['hashes']),
  'prior_snapshots':valid(prior['snapshots']),
  'SP_review_receipt':sha(SP) in (ROOT/SPR).read_text(),
  'NF_review_receipt':sha(NF) in (ROOT/LFR).read_text(),
  'integrator_receipts':all(sha(p) in (ROOT/RESULT).read_text() for p in [SP,SPR,NF,LFR]),
  'fourteen_controls':len(check['gates'])==14 and check['all_pass'] and all(check['gates'].values()),
  'check_inputs':valid(check['input_sha256'])}
 if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
 paths=set(prior['hashes'])|set(check['input_sha256'])|{PRIOR,SP,SPR,NF,LFR,RESULT,CHECK,str(Path(__file__).resolve().relative_to(ROOT))}
 snapshots={}
 for name in HEADS:
  dest=DEST/'snapshot-v1'/name;dest.parent.mkdir(parents=True,exist_ok=True)
  with dest.open('xb') as f:f.write((ROOT/name).read_bytes())
  snapshots[str(dest.relative_to(ROOT))]=sha(dest)
 r={'created_utc':datetime.now(timezone.utc).isoformat(),'all_pass':True,'gates':gates,
  'hashes':{p:sha(p) for p in sorted(paths)},'snapshots':snapshots,
  'scope':'Integrity/provenance only. Reviewed original-bank atlas and source-dual naturality on the declared embedding domain. Entire finite-support and replica-family admissibility remain open. Does not certify analytic correctness, physical replica sewing, entropy or novelty.',
  'replica_atlas_review_complete':True,'source_naturality_on_declared_domain_reviewed':True,
  'uniform_simultaneous_regulator_limit_proved':False,'physical_gravitational_cut_constructed':False,
  'physical_selected_EL_computed':False,'physical_entropy_computed':False,
  'missing_single_real_scalar_matter_computed':False,'full_goal_complete':False,'new_physics_claim':False}
 with REPORT.open('x') as f:json.dump(r,f,indent=2);f.write('\n')
 print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots)},indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
