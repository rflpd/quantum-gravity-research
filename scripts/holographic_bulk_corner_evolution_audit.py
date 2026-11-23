#!/usr/bin/env python3
"""Freeze/verify corner-evolution evidence. Integrity checks are not physics tests."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-corner-evolution-audit-20261026'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-initial-radial-audit-20261026/report-v1.json'
PARENT='docs/holographic_bulk_corner_evolution_argument_20261026.md'
EXPECTED='fc12face580117f050fd88f3b8232486358a9be7a604b1aa97bf9aed86afe77d'
REVIEWS=['docs/holographic_bulk_corner_evolution_action_review_20261026.md',
         'docs/holographic_bulk_corner_evolution_domain_review_20261026.md']
NOTES=[PARENT,'docs/holographic_bulk_corner_evolution_results_20261026.md']+REVIEWS
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
       'docs/holographic_bulk_reconstruction_goal_20261001.md',
       'docs/holographic_bulk_physical_cycle_log_20261024.md']
COMP='data/derived/holographic-corner-evolution-20261026/checks-v1.json'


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
           'prior_256_hashes':len(prior['hashes'])==256 and valid(prior['hashes']),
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
            'scope':'Reduced corner nonzero square-root front and reflecting selection; actual weak remainder cutoff bound and pre-front residual improvement. Internal reviews, not external peer review.',
            'model_nonzero_square_root_proved':True,
            'model_reflecting_selection_proved':True,
            'weak_remainder_cutoff_rate_proved':True,
            'actual_cap_front_coefficient_proved':False,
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
