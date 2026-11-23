#!/usr/bin/env python3
"""Freeze assembled-fold evidence; hashes certify integrity, not physics."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-assembled-fold-audit-20261026'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-bulk-continued-cap-audit-20261025/report-v1.json'
PARENT='docs/holographic_bulk_assembled_fold_domain_20261026.md'
PARENT_HASH='979889a74acdcb4e540bd82da446273863afad521c2a032820b86302304a1882'
OPTICAL='docs/holographic_bulk_optical_source_domain_20261026.md'
OPTICAL_HASH='22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df'
DOMAIN='docs/holographic_bulk_assembled_fold_domain_review_20261026.md'
SPECTRAL='docs/holographic_bulk_internal_fold_spectral_review_20261026.md'
SPECTRAL_HASH='592651927597eacc5408017867c083229a2aec8c8127b2cf1424da274b4dbb90'
NOTES=[PARENT,OPTICAL,DOMAIN,SPECTRAL,'docs/holographic_bulk_assembled_fold_results_20261026.md']
COMPONENTS='data/derived/holographic-bulk-internal-fold-20261026/checks-v1.json'
OPERATOR_SCRIPT='scripts/holographic_bulk_optical_operator_check.py'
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
    components=json.loads((ROOT/COMPONENTS).read_text())
    local=links()
    gates={
        'prior_gates':prior['all_pass'] and all(prior['gates'].values()),
        'prior_184_hashes':len(prior['hashes'])==184 and hashes_ok(prior['hashes']),
        'prior_8_snapshots':len(prior['snapshots'])==8 and hashes_ok(prior['snapshots']),
        'prior_links':all((ROOT/v['resolved']).exists() for v in prior['links']),
        'final_parent_hash':sha(ROOT/PARENT)==PARENT_HASH,
        'domain_parent_receipt':PARENT_HASH in (ROOT/DOMAIN).read_text(),
        'optical_hash_and_receipt':sha(ROOT/OPTICAL)==OPTICAL_HASH and OPTICAL_HASH in (ROOT/DOMAIN).read_text(),
        'spectral_hash':sha(ROOT/SPECTRAL)==SPECTRAL_HASH,
        'seven_finite_checks':components['all_pass'] and len(components['checks'])==7 and all(components['checks'].values()),
        'finite_check_inputs':hashes_ok(components['input_hashes']),
        'local_links':all(v['exists'] for v in local),
    }
    if not all(gates.values()):
        print(json.dumps({'all_pass':False,'gates':gates},indent=2))
        return 1
    paths=set(prior['hashes'])|set(NOTES)
    paths.update([PRIOR,str(Path(__file__).resolve().relative_to(ROOT))])
    paths.update(v['resolved'] for v in local
                 if (ROOT/v['resolved']).is_file() and v['resolved'] not in MUTABLE)
    paths.update(components["input_hashes"])
    paths.update([COMPONENTS,OPERATOR_SCRIPT])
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
            'scope':'Integrity of assembled-frequency analysis, independently reviewed cap/source domains, and finite-matrix checks. No full AdS continuum or physical entropy test.',
            'new_result_scope':'Uniform reduced UV coefficient bound; original cap higher trace domain; actual fixed-angle scalar sharp UV energy threshold.',
            'actual_spacetime_fold_bound_proved':False,
            'proposed_compact_metric_UV_lemma_verified':False,
            'surface_coefficient_numerically_evaluated':False,
            'transported_alpha_continuity_proved':False,
            'physical_T2_computed':False,
            'physical_source_residual_computed':False,
            'full_goal_complete':False,'new_physics_claim':False,
            'new_numerical_source_campaigns':0,
            'note':'Mutable heads/log snapshotted. Reduced frequency bounds and source domains do not establish the assembled physical fold; next compact-metric proof is a proposal.'}
    REPORT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_pass':True,'gates':gates,'hashes':len(paths),
                      'snapshots':len(snapshots),'links':len(local)},indent=2))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
