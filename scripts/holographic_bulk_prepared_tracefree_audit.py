#!/usr/bin/env python3
"""Freeze/verify prepared-tracefree evidence. Integrity checks are not physics tests."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-prepared-tracefree-audit-20261026'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-tensor-energy-audit-20261026/report-v1.json'
PARENT='docs/holographic_bulk_prepared_tracefree_argument_20261026.md'
EXPECTED='6ad6a4f70c9f3c4bab8cae7120660107ae5a6590242dd481540d65bca4a10fe7'
REVIEWS=['docs/holographic_bulk_prepared_tracefree_action_review_20261026.md',
         'docs/holographic_bulk_prepared_tracefree_domain_review_20261026.md']
NOTES=[PARENT,'docs/holographic_bulk_prepared_tracefree_results_20261026.md']+REVIEWS
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
       'docs/holographic_bulk_reconstruction_goal_20261001.md',
       'docs/holographic_bulk_physical_cycle_log_20261024.md']
COMP='data/derived/holographic-prepared-tracefree-20261026/checks-v1.json'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def valid(items):
    return all((ROOT/p).is_file() and sha(ROOT/p)==h for p,h in items.items())


def links():
    out=[]
    for note in NOTES:
        body=(ROOT/note).read_text()
        body=re.sub(r'(?ms)^(```|~~~)[^\n]*\n.*?^\1[ \t]*$', '', body)
        body=re.sub(r'`[^`\n]*`','',body)
        for target in re.findall(r'\]\(([^)]+)\)',body):
            if '://' in target or target.startswith('#'):
                continue
            resolved=((ROOT/note).parent/target.split('#',1)[0]).resolve()
            out.append({'source':note,'target':target,'resolved':str(resolved.relative_to(ROOT))})
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['freeze','verify'])
    if ap.parse_args().mode=='verify':
        report=json.loads(REPORT.read_text())
        gates={'recorded_gates':report['all_pass'] and all(report['gates'].values()),
               'immutable_hashes':valid(report['hashes']),
               'snapshots':valid(report['snapshots']),
               'links':all((ROOT/x['resolved']).is_file() for x in report['links'])}
        print(json.dumps({'all_pass':all(gates.values()),'gates':gates,
                          'hashes':len(report['hashes']),'snapshots':len(report['snapshots']),
                          'links':len(report['links'])},indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():
        raise SystemExit('Refusing to overwrite a frozen report.')
    prior=json.loads((ROOT/PRIOR).read_text())
    comp=json.loads((ROOT/COMP).read_text())
    local=links()
    gates={'prior_gates':prior['all_pass'] and all(prior['gates'].values()),
           'prior_237_hashes':len(prior['hashes'])==237 and valid(prior['hashes']),
           'prior_snapshots':valid(prior['snapshots']),
           'prior_links':all((ROOT/x['resolved']).is_file() for x in prior['links']),
           'parent_hash':sha(ROOT/PARENT)==EXPECTED,
           'both_review_receipts':all(EXPECTED in (ROOT/p).read_text() for p in REVIEWS),
           'mechanical_checks':comp['all_pass'] and all(comp['gates'].values()),
           'mechanical_inputs':valid(comp['input_sha256']),
           'local_links':all((ROOT/x['resolved']).is_file() for x in local)}
    if not all(gates.values()):
        print(json.dumps(gates,indent=2))
        return 1
    paths=set(prior['hashes'])|set(NOTES)|set(comp['input_sha256'])
    paths.update([PRIOR,COMP,str(Path(__file__).resolve().relative_to(ROOT))])
    paths.update(x['resolved'] for x in local if x['resolved'] not in HEADS)
    snapshots={}
    for name in NOTES+HEADS:
        dest=DEST/'snapshot-v1'/name
        if dest.exists():
            raise SystemExit('Refusing to overwrite snapshot '+name)
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report={'created_utc':datetime.now(timezone.utc).isoformat(),
            'all_pass':True,'gates':gates,'hashes':{p:sha(ROOT/p) for p in sorted(paths)},
            'snapshots':snapshots,'links':local,
            'scope':'Original Gaussian tangential source and initial cap norm; conserved-source projection and sourced-Hessian Cauchy contact; radial obstruction to universal tangential-only energy remedies. Internal reviews, not external peer review.',
            'actual_gaussian_tangential_initial_norm_proved':True,
            'conserved_source_decomposition_checked':True,
            'scalar_cauchy_contact_retained':True,
            'universal_tangential_only_energy_remedy_refuted':True,
            'actual_cap_membership_proved':False,
            'actual_cap_tensor_propagation_estimate_proved':False,
            'physical_T2_computed':False,'full_goal_complete':False,'new_physics_claim':False,
            'new_source_campaigns':0}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'hashes':len(paths),'snapshots':len(snapshots),
                      'links':len(local)},indent=2))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
