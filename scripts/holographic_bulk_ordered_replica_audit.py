#!/usr/bin/env python3
"""Freeze/verify interval11 lineage; not a continuum physics certificate."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-ordered-replica-audit-20261025'
REPORT=DEST/'report-v1.json'
PREVIOUS='data/derived/holographic-bulk-labelled-reduction-audit-20261025/report-v1.json'
ALGEBRA='data/derived/holographic-bulk-ordered-replica-20261025/quantum-control-v1.json'
MIXED='data/derived/holographic-bulk-ordered-replica-20261025/mixed-resolvent-v1.json'
NOTES=['docs/holographic_bulk_'+name+'_20261025.md' for name in (
    'quantum_ordering_exchange_control','ordered_replica_word_review',
    'ordered_replica_domain_review','ordering_channel_correction_review',
    'ordered_replica_results','mixed_resolvent_response')]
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
    mixed=json.loads((ROOT/MIXED).read_text())
    # The domain review records ten old frozen inputs and two concurrent
    # receipts. The latter are provenance, not a full independent review.
    reviewed=dict(re.findall(r'^((?:docs|scripts)/[^\n]+)\n([a-f0-9]{64})$',
                            (ROOT/NOTES[2]).read_text(),flags=re.M))
    local=links()
    gates={
        'prior_recorded_gates':all(prior['gates'].values()),
        'prior_115_hashes':len(prior['hashes'])==115 and hashes_ok(prior['hashes']),
        'prior_9_snapshots':len(prior['snapshots'])==9 and hashes_ok(prior['snapshots']),
        'prior_links':all((ROOT/v['resolved']).exists() for v in prior['links']),
        'twenty_two_exact_checks':len(algebra['checks'])==22 and algebra['all_pass'] and all(algebra['checks'].values()),
        'algebra_inputs':hashes_ok(algebra['input_hashes']),
        'mixed_cyclic_word_checks':len(mixed['checks'])==4 and mixed['all_pass'] and all(mixed['checks'].values()),
        'mixed_inputs':hashes_ok(mixed['input_hashes']),
        'twelve_input_receipts':len(reviewed)==12 and hashes_ok(reviewed),
        'reviewed_parent_control':sha(ROOT/NOTES[0])=='3e389625d123715d694b0692f5e557b12f06f94ffcc41d6f5b5547d2a2527838',
        'completed_channel_review':sha(ROOT/NOTES[3])=='e53bac63ab09aedcc6ebd8a26180ccdc7bbb8cb19d9e68cc77f75292d5c01d14',
        'local_links':all(v['exists'] for v in local),
    }
    if not all(gates.values()):
        print(json.dumps({'all_pass':False,'gates':gates},indent=2))
        return 1
    files=set(prior['hashes'])|set(NOTES)|set(algebra['input_hashes'])|set(mixed['input_hashes'])|set(reviewed)
    files.update([PREVIOUS,ALGEBRA,MIXED,str(Path(__file__).resolve().relative_to(ROOT))])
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
          'scope':'Exact diagnostic algebra, immutable inputs and documentary lineage. Does not certify the source-integrated continuum metric coefficient or physical residual.',
          'all_pass':all(gates.values()),'gates':gates,'hashes':hashes,
          'snapshots':snapshots,'links':local,'review_input_receipts':reviewed,
          'new_numerical_source_campaigns':0,
          'claims_not_established':['source-integrated labelled metric-resolvent continuity',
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
