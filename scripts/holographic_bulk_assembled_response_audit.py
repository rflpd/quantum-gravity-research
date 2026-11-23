#!/usr/bin/env python3
"""Freeze/verify interval12 lineage; not a continuum physics certificate."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-assembled-response-audit-20261025'
REPORT=DEST/'report-v1.json'
PREVIOUS='data/derived/holographic-bulk-ordered-replica-audit-20261025/report-v1.json'
ALGEBRA='data/derived/holographic-bulk-assembled-response-20261025/algebra-v1.json'
NOTES=['docs/holographic_bulk_'+name+'_20261025.md' for name in (
    'normalized_quantum_response','assembled_metric_domain_review',
    'positive_cut_response_review','joint_metric_resolvent_review',
    'assembled_response_results')]
MUTABLE=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
         'docs/holographic_bulk_reconstruction_goal_20261001.md',
         'docs/holographic_bulk_physical_cycle_log_20261024.md']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes_ok(values):
    return all((ROOT/p).is_file() and sha(ROOT/p)==h for p,h in values.items())


def links():
    result=[]
    for name in NOTES:
        body=(ROOT/name).read_text()
        body=re.sub(r'(?ms)^```[^\n]*\n.*?^```[ \t]*$', '',body)
        body=re.sub(r'`[^`\n]*`','',body)
        for target in re.findall(r'\]\(([^)]+)\)',body):
            if '://' in target or target.startswith('#'):
                continue
            dest=((ROOT/name).parent/target.split('#',1)[0]).resolve()
            result.append({'source':name,'target':target,
                           'resolved':str(dest.relative_to(ROOT)),
                           'exists':dest.exists() or dest==REPORT})
    return result


def verify():
    data=json.loads(REPORT.read_text())
    checks={'recorded_gates':all(data['gates'].values()),
            'working_hashes':hashes_ok(data['hashes']),
            'snapshots':hashes_ok(data['snapshots']),
            'links':all((ROOT/v['resolved']).exists() for v in data['links'])}
    print(json.dumps({'all_pass':all(checks.values()),'checks':checks,
                     'files':len(data['hashes']),'snapshots':len(data['snapshots']),
                     'links':len(data['links'])},indent=2))
    return 0 if all(checks.values()) else 1


def freeze():
    if REPORT.exists():
        raise SystemExit('Frozen report exists; use --verify.')
    prior=json.loads((ROOT/PREVIOUS).read_text())
    algebra=json.loads((ROOT/ALGEBRA).read_text())
    reviewed={NOTES[0]:'814f84b4fcc6454aea53098e049b7e4193290478a9e0481ccc690114ce915c55'}
    local=links()
    gates={
        'prior_recorded_gates':all(prior['gates'].values()),
        'prior_129_hashes':len(prior['hashes'])==129 and hashes_ok(prior['hashes']),
        'prior_10_snapshots':len(prior['snapshots'])==10 and hashes_ok(prior['snapshots']),
        'prior_links':all((ROOT/v['resolved']).exists() for v in prior['links']),
        'thirteen_exact_checks':len(algebra['checks'])==13 and algebra['all_pass'] and all(algebra['checks'].values()),
        'algebra_inputs':hashes_ok(algebra['input_hashes']),
        'reviewed_parent_hash':hashes_ok(reviewed),
        'parent_receipt_in_both_reviews':all(reviewed[NOTES[0]] in (ROOT/NOTES[i]).read_text() for i in (2,3)),
        'completed_joint_review':sha(ROOT/NOTES[3])=='55ae197edd0d8a95b750aad7f6e24b6b634721d3556c82e66b67a606aa7e49ab',
        'local_links':all(v['exists'] for v in local),
    }
    if not all(gates.values()):
        print(json.dumps({'all_pass':False,'gates':gates},indent=2))
        return 1
    files=set(prior['hashes'])|set(NOTES)|set(algebra['input_hashes'])|set(reviewed)
    files.update([PREVIOUS,ALGEBRA,str(Path(__file__).resolve().relative_to(ROOT))])
    for link in local:
        p=ROOT/link['resolved']
        if p.is_file() and p!=REPORT and link['resolved'] not in MUTABLE:
            files.add(link['resolved'])
    hashes={p:sha(ROOT/p) for p in sorted(files)}
    snapshots={}
    for p in NOTES+MUTABLE:
        dst=DEST/'snapshot-v1'/p
        dst.parent.mkdir(parents=True,exist_ok=True)
        if dst.exists():
            raise SystemExit('Existing snapshot: '+str(dst))
        dst.write_bytes((ROOT/p).read_bytes())
        snapshots[str(dst.relative_to(ROOT))]=sha(dst)
    gates['snapshot_match']=all(sha(ROOT/p)==sha(DEST/'snapshot-v1'/p) for p in NOTES+MUTABLE)
    data={'created_utc':datetime.now(timezone.utc).isoformat(),
          'scope':'Exact normalized response algebra, immutable inputs and documentary lineage. Does not certify the source-integrated continuum metric coefficient or physical residual.',
          'all_pass':all(gates.values()),'gates':gates,'hashes':hashes,
          'snapshots':snapshots,'links':local,'review_input_receipts':reviewed,
          'new_numerical_source_campaigns':0,
          'claims_not_established':['original physical cut-basis and interface identification',
                                    'source-integrated labelled metric-resolvent continuity',
                                    'original replica-to-physical cut matching',
                                    'full selected EL remainder','full gravitational entropy coefficient',
                                    'novelty, new physics or quantum-gravity unification'],
          'note':'Mutable heads/logs are snapshotted, not locked. Internal AI review is not external peer review.'}
    REPORT.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'report':str(REPORT.relative_to(ROOT)),
                     'all_pass':data['all_pass'],'gates':gates,'files':len(hashes),
                     'snapshots':len(snapshots),'links':len(local)},indent=2))
    return 0 if data['all_pass'] else 1


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--freeze',action='store_true')
    group.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    raise SystemExit(verify() if args.verify else freeze())
