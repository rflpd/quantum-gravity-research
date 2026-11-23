#!/usr/bin/env python3
"""Audit only this physical-candidate batch, preserving the failed run."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-physical-candidate-audit-20261024'


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    OUT.mkdir(exist_ok=False)
    configs=[
      ('holographic-bulk-radial-contact-algebra-v1','algebra_checks_pass',True,11),
      ('holographic-bulk-boundary-mode-current-v1','all_pass',False,6),
      ('holographic-bulk-boundary-mode-current-postprocess-v1','all_pass',True,8),
      ('holographic-bulk-boundary-mode-kernel-v1','all_pass',True,6),
    ]
    expected_failures={'radial_density_is_constant_times_chi_squared_derivative',
                       'integral_matches_Brown_York','integral_matches_boundary_scalar'}
    checked=[];rows=[];files={}
    for dirname,key,expected,count in configs:
        folder=ROOT/'data/derived'/dirname
        reportpath=folder/'report.json'
        report=json.loads(reportpath.read_text())
        files[str(reportpath.relative_to(ROOT))]=sha(reportpath)
        for name,expected_hash in report['inputs'].items():
            actual=sha(ROOT/name)
            checked.append({'path':name,'expected':expected_hash,'actual':actual,'match':actual==expected_hash})
            files[name]=actual
        for name,expected_hash in report['artifacts'].items():
            path=folder/name;actual=sha(path)
            checked.append({'path':str(path.relative_to(ROOT)),'expected':expected_hash,'actual':actual,'match':actual==expected_hash})
            files[str(path.relative_to(ROOT))]=actual
        failed={k for k,v in report['checks'].items() if not v}
        good=(report[key] is expected and len(report['checks'])==count)
        if dirname=='holographic-bulk-boundary-mode-current-v1':good=good and failed==expected_failures
        else:good=good and not failed
        rows.append({'directory':dirname,'expected_status':expected,'recorded_status':report[key],
                     'checks':len(report['checks']),'failed_checks':sorted(failed),'status_matches':good})
    documents=[
      'holographic_bulk_source_vertex_review_20261024.md',
      'holographic_bulk_contact_placement_review_20261024.md',
      'holographic_bulk_radial_contact_review_20261024.md',
      'holographic_bulk_radial_contact_candidate_20261024.md',
      'holographic_bulk_radial_contact_algebra_protocol_20261024.md',
      'holographic_bulk_boundary_mode_current_protocol_20261024.md',
      'holographic_bulk_boundary_mode_current_correction_20261024.md',
      'holographic_bulk_boundary_mode_completion_20261024.md',
      'holographic_bulk_boundary_mode_modular_transport_20261024.md',
    ]
    for name in documents:files['docs/'+name]=sha(ROOT/'docs'/name)
    files['scripts/holographic_bulk_physical_candidate_audit.py']=sha(Path(__file__))
    result={'recorded_hash_checks':checked,'files':files,'reports':rows,
            'checks':{'all_recorded_hashes_match':all(r['match'] for r in checked),
                      'all_report_dispositions_match':all(r['status_matches'] for r in rows),
                      'failed_run_preserved':rows[1]['recorded_status'] is False,
                      'all_three_reviews_present':all((ROOT/'docs'/n).is_file() for n in documents[:3])},
            'full_goal_complete':False,'actual_selected_source_residual_computed':False,
            'scope':'Integrity and recorded check dispositions; not independent physics proof.'}
    result['all_pass']=all(result['checks'].values())
    with (OUT/'report-v1.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps({'all_pass':result['all_pass'],'recorded_hashes':len(checked),
                      'unique_hashed_files':len(files),'reports':rows}))
    raise SystemExit(0 if result['all_pass'] else 1)


if __name__=='__main__':main()
