#!/usr/bin/env python3
"""Freeze interval/conditional-pairing provenance, not analytic proof checking."""
import argparse
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-n2-bounds-pairing-audit-20261030'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-n2-coefficient-audit-20261030/report-v1.json'
REVIEWS=['docs/holographic_bulk_fold_full_pairing_review_20261030.md',
         'docs/holographic_bulk_n2_sign_certificate_review_20261030.md']
CANDIDATE='docs/holographic_bulk_n2_tail_bound_candidate_20261030.md'
RESULT='docs/holographic_bulk_n2_bounds_pairing_results_20261030.md'
BASE='data/derived/holographic-n2-tail-enclosure-20261030/'
CHECK=BASE+'local-patch-v1.json'
TAILS=[BASE+'mass2048-v1.json',BASE+'mass4096-v1.json']
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
       'docs/holographic_bulk_reconstruction_goal_20261001.md',
       'docs/holographic_bulk_physical_cycle_log_20261024.md']

def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def valid(items):return all((ROOT/p).is_file() and sha(p)==h for p,h in items.items())
def ends(value):return [Decimal(t.strip()) for t in value.strip('[]').split(',')]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['freeze','verify']);mode=ap.parse_args().mode
    if mode=='verify':
        r=json.loads(REPORT.read_text())
        gates=dict(recorded=r['all_pass'] and all(r['gates'].values()),
                   immutable_hashes=valid(r['hashes']),snapshots=valid(r['snapshots']))
        print(json.dumps(dict(all_pass=all(gates.values()),gates=gates,
                             hashes=len(r['hashes']),snapshots=len(r['snapshots'])),indent=2))
        return 0 if all(gates.values()) else 1
    if REPORT.exists():raise SystemExit('Refusing frozen overwrite')
    prior=json.loads((ROOT/PRIOR).read_text());check=json.loads((ROOT/CHECK).read_text())
    tails=[json.loads((ROOT/p).read_text()) for p in TAILS]
    coarse,fine=[ends(t['mass_interval']) for t in tails]
    gates=dict(prior_recorded=prior['all_pass'] and all(prior['gates'].values()),
        prior_560_hashes=len(prior['hashes'])==560 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        review_receipts=all(sha(p) in (ROOT/RESULT).read_text() for p in REVIEWS),
        candidate_review_receipt=sha(CANDIDATE) in (ROOT/REVIEWS[1]).read_text(),
        six_patch_controls=len(check['gates'])==6 and check['all_pass'] and all(check['gates'].values()),
        input_receipts=valid(check['input_sha256']) and all(valid(t['input_sha256']) for t in tails),
        nested_center_mass=coarse[0]<=fine[0]<=fine[1]<=coarse[1],
        positive_separations=all(ends(row['separation_envelope'])[0]>0 for t in tails for row in t['rows']),
        radius3_tail_upper=ends(tails[1]['rows'][0]['coefficient_tail_envelope'])[1]<Decimal('4.661e-37'))
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(REVIEWS)|set(check['input_sha256'])|set(TAILS)|{
        PRIOR,CANDIDATE,RESULT,CHECK,str(Path(__file__).resolve().relative_to(ROOT))}
    for t in tails:paths.update(t['input_sha256'])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as handle:handle.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report=dict(created_utc=datetime.now(timezone.utc).isoformat(),all_pass=True,gates=gates,
        hashes={p:sha(p) for p in sorted(paths)},snapshots=snapshots,
        scope='Integrity only: far tail and one restricted fold patch bounded; leading local full-kernel pairing reviewed. Complete sign, actual tangential remainder and global physical exchange remain open.',
        coefficient_sign_certified=False,all_diagonal_preimages_covered=False,
        local_leading_pairing_review_complete=True,actual_tangential_remainder_bounded=False,
        full_graviton_exchange_proved=False,physical_entropy_computed=False,
        full_goal_complete=False,new_physics_claim=False)
    with REPORT.open('x') as handle:json.dump(report,handle,indent=2);handle.write('\n')
    print(json.dumps(dict(all_pass=True,hashes=len(paths),snapshots=len(snapshots)),indent=2));return 0

if __name__=='__main__':raise SystemExit(main())
