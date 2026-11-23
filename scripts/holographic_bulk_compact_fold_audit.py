#!/usr/bin/env python3
"""Freeze compact-fold evidence; hashes certify integrity, not physics."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-compact-fold-audit-20261026'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-assembled-fold-audit-20261026/report-v1.json'
PARENT='docs/holographic_bulk_compact_fold_argument_20261026.md'
PARENT_HASH='c26da5dd110a552dad913fae51180f6218c226757a9bf45a2a3223d039bd2320'
REVIEWS=['docs/holographic_bulk_compact_fold_action_review_20261026.md',
         'docs/holographic_bulk_compact_fold_domain_review_20261026.md']
NOTES=[PARENT,'docs/holographic_bulk_compact_fold_results_20261026.md']+REVIEWS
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
        # This frozen parent's inline spectral projector is mathematical
        # notation, not an intended file link. Preserve the reviewed bytes;
        # record this exact rendering exception in the receipt below.
        if p==PARENT:
            body=body.replace('E_(mu,L)=1_[mu,L](h).',
                              'E_(mu,L)=1_interval(mu,L)(h).')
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
    component_path='data/derived/holographic-compact-fold-20261026/checks-v1.json'
    components=json.loads((ROOT/component_path).read_text())
    reference_path='data/derived/holographic-compact-fold-20261026/sources/reference.json'
    reference=json.loads((ROOT/reference_path).read_text())
    local=links()
    gates={
        'prior_gates':prior['all_pass'] and all(prior['gates'].values()),
        'prior_194_hashes':len(prior['hashes'])==194 and hashes_ok(prior['hashes']),
        'prior_9_snapshots':len(prior['snapshots'])==9 and hashes_ok(prior['snapshots']),
        'prior_links':all((ROOT/v['resolved']).exists() for v in prior['links']),
        'final_parent_hash':sha(ROOT/PARENT)==PARENT_HASH,
        'two_final_parent_receipts':all(PARENT_HASH in (ROOT/p).read_text() for p in REVIEWS),
        'local_links':all(v['exists'] for v in local),
        'four_mechanical_checks':components['all_pass'] and len(components['checks'])==4 and all(components['checks'].values()),
        'mechanical_input_hashes':hashes_ok(components['input_hashes']),
        'primary_reference_record':reference['primary_url']=='https://dlmf.nist.gov/14.20#vi' and 'HTTP403' in reference['retrieval'],
    }
    if not all(gates.values()):
        print(json.dumps({'all_pass':False,'gates':gates},indent=2))
        return 1
    paths=set(prior['hashes'])|set(NOTES)
    paths.update([PRIOR,str(Path(__file__).resolve().relative_to(ROOT))])
    paths.update(v['resolved'] for v in local
                 if (ROOT/v['resolved']).is_file() and v['resolved'] not in MUTABLE)
    paths.update(components["input_hashes"])
    paths.update([component_path,reference_path])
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
            'notation_link_exceptions':[{
                'source':PARENT,'text':'E_(mu,L)=1_[mu,L](h).',
                'reason':'Inline spectral-projector notation renders an unintended h link. Excluded from intended-file-link checks; frozen reviewed bytes preserved.'}],
            'scope':'Integrity of compact assembled matter-vertex argument, action/domain review receipts, coordinate/frequency checks and primary-source reference. No full physical entropy test or external peer review.',
            'new_result_scope':'Actual same-source compact-real-metric matter-vertex continuum limit, upper and lower scalar frequency control, O(mu) local error and direct-time bound.',
            'compact_matter_vertex_analytic_review_complete':True,
            'noncompact_b_cap_pairing_proved':False,
            'both_geodesic_source_rows_included':False,
            'surface_coefficient_numerically_evaluated':False,
            'transported_alpha_continuity_proved':False,
            'physical_T2_computed':False,
            'physical_source_residual_computed':False,
            'full_goal_complete':False,'new_physics_claim':False,
            'new_numerical_source_campaigns':0,
            'note':'Mutable heads/log snapshotted. Compact real metric tests are not the actual noncompact gravitational cap; source rows and physical comparison remain.'}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'gates':gates,'hashes':len(paths),
                      'snapshots':len(snapshots),'links':len(local)},indent=2))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
