#!/usr/bin/env python3
"""Freeze continued-cap analytic and component evidence; hashes certify integrity, not physics."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-continued-cap-audit-20261025'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-conserved-join-audit-20261025/report-v1.json'
PARENT='docs/holographic_bulk_continued_cap_argument_20261025.md'
PARENT_HASH='190b0a2cda2f6655b8f2bbe54068b9db5f47d99eaa7c4792c35cf4e0c87dd4f9'
REVIEWS=['docs/holographic_bulk_continued_cap_action_review_20261025.md',
         'docs/holographic_bulk_continued_cap_domain_review_20261025.md']
NOTES=[PARENT,'docs/holographic_bulk_continued_cap_results_20261025.md']+REVIEWS
MUTABLE=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
         'docs/holographic_bulk_reconstruction_goal_20261001.md',
         'docs/holographic_bulk_physical_cycle_log_20261024.md']


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def hashes_ok(d):
    return all((ROOT/p).is_file() and sha(ROOT/p)==h for p,h in d.items())


def links():
    out=[]
    for p in NOTES:
        body=(ROOT/p).read_text()
        body=re.sub(r'(?ms)^```[^\n]*\n.*?^```[ \t]*$', '',body)
        body=re.sub(r'`[^`\n]*`','',body)
        for link in re.findall(r'\]\(([^)]+)\)',body):
            if '://' in link or link.startswith('#'):
                continue
            dst=((ROOT/p).parent/link.split('#',1)[0]).resolve()
            out.append({'source':p,'target':link,
                        'resolved':str(dst.relative_to(ROOT)),
                        'exists':dst.exists() or dst==REPORT})
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['freeze','verify'])
    mode=ap.parse_args().mode
    if mode=='verify':
        d=json.loads(REPORT.read_text())
        checks={'recorded_gates':d['all_pass'] and all(d['gates'].values()),
                'immutable_inputs':hashes_ok(d['hashes']),
                'snapshots':hashes_ok(d['snapshots']),
                'links':all((ROOT/v['resolved']).exists() for v in d['links'])}
        print(json.dumps({'all_pass':all(checks.values()),'checks':checks,
                          'hashes':len(d['hashes']),'snapshots':len(d['snapshots']),
                          'links':len(d['links'])},indent=2))
        return 0 if all(checks.values()) else 1
    if REPORT.exists():
        raise SystemExit('Frozen report exists; refusing overwrite.')
    prior=json.loads((ROOT/PRIOR).read_text())
    algebra_path="data/derived/holographic-bulk-continued-cap-20261025/algebra-v1.json"
    algebra=json.loads((ROOT/algebra_path).read_text())
    local=links()
    gates={
        'prior_gates':prior['all_pass'] and all(prior['gates'].values()),
        'prior_176_hashes':len(prior['hashes'])==176 and hashes_ok(prior['hashes']),
        'prior_8_snapshots':len(prior['snapshots'])==8 and hashes_ok(prior['snapshots']),
        'prior_links':all((ROOT/v['resolved']).exists() for v in prior['links']),
        'final_parent_hash':sha(ROOT/PARENT)==PARENT_HASH,
        'two_final_parent_receipts':all(PARENT_HASH in (ROOT/p).read_text() for p in REVIEWS),
        'local_links':all(v['exists'] for v in local),
        'five_component_checks':algebra['all_pass'] and len(algebra['checks'])==5 and all(algebra['checks'].values()),
        'component_input_hashes':hashes_ok(algebra['input_hashes']),
    }
    if not all(gates.values()):
        print(json.dumps({'all_pass':False,'gates':gates},indent=2))
        return 1
    paths=set(prior['hashes'])|set(NOTES)
    paths.update([PRIOR,str(Path(__file__).resolve().relative_to(ROOT))])
    paths.update(v['resolved'] for v in local
                 if (ROOT/v['resolved']).is_file() and v['resolved'] not in MUTABLE)
    paths.update(algebra["input_hashes"])
    paths.add(algebra_path)
    snapshots={}
    for p in NOTES+MUTABLE:
        dest=DEST/'snapshot-v1'/p
        dest.parent.mkdir(parents=True,exist_ok=True)
        if dest.exists():
            raise SystemExit('Existing snapshot '+str(dest))
        dest.write_bytes((ROOT/p).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report={'created_utc':datetime.now(timezone.utc).isoformat(),
            'all_pass':True,'gates':gates,
            'hashes':{p:sha(ROOT/p) for p in sorted(paths)},
            'snapshots':snapshots,'links':local,
            'scope':'Integrity of analytic arguments, two internal review receipts, and exact local component checks. No contour-limit test or external peer review.',
            'new_result_scope':'Actual-cap sewing against compact real tests and differentiated-observation initial current correction; weighted and unweighted trace norms required.',
            'actual_unregulated_fold_limit_proved':False,
            'new_sourced_split_claim':False,
            'surface_coefficient_numerically_evaluated':False,
            'transported_alpha_continuity_proved':False,
            'physical_T2_computed':False,
            'physical_source_residual_computed':False,
            'full_goal_complete':False,'new_physics_claim':False,
            'new_numerical_source_campaigns':0,
            'note':'Mutable heads/log snapshotted. Compact-test sewing and local tensor algebra do not establish the unregulated two-angle fold or physical entropy.'}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'gates':gates,'hashes':len(paths),
                      'snapshots':len(snapshots),'links':len(local)},indent=2))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
