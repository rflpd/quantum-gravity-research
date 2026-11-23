#!/usr/bin/env python3
"""Freeze/verify entry-assessment evidence; not a physical entropy certificate."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-selected-tree-entry-audit-20261025'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-cut-transport-audit-20261025/report-v1.json'
TOPOLOGY='data/derived/holographic-bulk-selected-tree-entry-20261025/topology-v1.json'
NOTES=['docs/holographic_bulk_selected_tree_entry_'+s+'_20261025.md'
       for s in ('protocol','argument','decision')]
MUTABLE=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
         'docs/holographic_bulk_reconstruction_goal_20261001.md',
         'docs/holographic_bulk_physical_cycle_log_20261024.md']


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def hashes_ok(values):
    return all((ROOT/p).is_file() and sha(ROOT/p)==h for p,h in values.items())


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
        raise SystemExit('Existing frozen receipt; refusing overwrite.')
    prior=json.loads((ROOT/PRIOR).read_text())
    topo=json.loads((ROOT/TOPOLOGY).read_text())
    local=links()
    gates={
        'prior_gates':prior['all_pass'] and all(prior['gates'].values()),
        'prior_149_hashes':len(prior['hashes'])==149 and hashes_ok(prior['hashes']),
        'prior_10_snapshots':len(prior['snapshots'])==10 and hashes_ok(prior['snapshots']),
        'prior_links':all((ROOT/v['resolved']).exists() for v in prior['links']),
        'eleven_topology_checks':len(topo['checks'])==11 and topo['all_pass'] and all(topo['checks'].values()),
        'topology_inputs':hashes_ok(topo['input_hashes']),
        'pairing_count':topo['visited_pairings']==315,
        'four_selected_structures':len(topo['selected_counts'])==4,
        'local_links':all(v['exists'] for v in local),
    }
    if not all(gates.values()):
        print(json.dumps({'all_pass':False,'gates':gates},indent=2))
        return 1
    paths=set(prior['hashes'])|set(topo['input_hashes'])|set(NOTES)
    paths.update([PRIOR,TOPOLOGY,str(Path(__file__).resolve().relative_to(ROOT))])
    paths.update(v['resolved'] for v in local
                 if (ROOT/v['resolved']).is_file() and v['resolved'] not in MUTABLE)
    snapshots={}
    for p in NOTES+MUTABLE:
        dest=DEST/'snapshot-v1'/p
        dest.parent.mkdir(parents=True,exist_ok=True)
        if dest.exists():
            raise SystemExit('Existing snapshot '+str(dest))
        dest.write_bytes((ROOT/p).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report={'created_utc':datetime.now(timezone.utc).isoformat(),
            'all_pass':all(gates.values()),'gates':gates,
            'hashes':{p:sha(ROOT/p) for p in sorted(paths)},
            'snapshots':snapshots,'links':local,
            'scope':'Selected Wick topology and documentary integrity. The Euclidean bound is an analytic parent derivation using previously reviewed inputs, not independently reviewed here.',
            'physical_entry_criterion_passed':False,
            'physical_source_residual_computed':False,
            'full_goal_complete':False,
            'new_numerical_source_campaigns':0,
            'new_agents':0,
            'primary_metadata_observation':{'date_utc':'2026-10-25',
                'url':'https://arxiv.org/abs/2512.11754',
                'listed_latest_version':'v2','version_date':'2026-04-14'},
            'note':'Mutable heads/log are snapshotted; no full continuum, entropy, novelty or unification claim.'}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':report['all_pass'],'gates':gates,
                      'hashes':len(report['hashes']),'snapshots':len(snapshots),
                      'links':len(local)},indent=2))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
