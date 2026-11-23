#!/usr/bin/env python3
"""Freeze local-pairing and positive-region evidence; not a proof checker."""
import argparse
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-n2-local-pairing-audit-20261030'
REPORT=DEST/'report-v1.json'
PRIOR='data/derived/holographic-n2-bounds-pairing-audit-20261030/report-v1.json'
REVIEWS=['docs/holographic_bulk_fold_tangential_regularity_review_20261030.md',
         'docs/holographic_bulk_n2_sign_plane_review_20261030.md']
RESULT='docs/holographic_bulk_n2_local_pairing_positive_region_results_20261030.md'
CANDIDATE='docs/holographic_bulk_n2_positive_box_candidate_20261030.md'
BASE='data/derived/holographic-n2-positive-box-20261030/'
BOXES=[BASE+n+'-v1.json' for n in ['box2','box4','box8','box8_factorized','box16_factorized']]
CHECK=BASE+'sign-plane-controls-v1.json'
HEADS=['AGENT_HANDOFF.md','docs/RESEARCH_STATE.md',
       'docs/holographic_bulk_reconstruction_goal_20261001.md',
       'docs/holographic_bulk_physical_cycle_log_20261024.md']

def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def valid(items):return all((ROOT/p).is_file() and sha(p)==h for p,h in items.items())
def ends(s):return [Decimal(v.strip()) for v in s.strip('[]').split(',')]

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
    prior=json.loads((ROOT/PRIOR).read_text())
    boxes=[json.loads((ROOT/p).read_text()) for p in BOXES]
    check=json.loads((ROOT/CHECK).read_text())
    intervals=[ends(b['contribution_interval']) for b in boxes]
    fine=intervals[-1];direct=intervals[2];fact=intervals[3]
    gates=dict(prior_recorded=prior['all_pass'] and all(prior['gates'].values()),
        prior_571_hashes=len(prior['hashes'])==571 and valid(prior['hashes']),
        prior_snapshots=valid(prior['snapshots']),
        review_receipts=all(sha(p) in (ROOT/RESULT).read_text() for p in REVIEWS),
        candidate_receipt=sha(CANDIDATE) in (ROOT/REVIEWS[1]).read_text(),
        input_receipts=valid(check['input_sha256']) and all(valid(b['input_sha256']) for b in boxes),
        all_same_box=all(b['box']==boxes[0]['box'] for b in boxes),
        coarse_failure_preserved=intervals[0][0]<0<intervals[0][1] and not boxes[0]['contribution_lower_positive'],
        positive_refinements=all(b['contribution_lower_positive'] and b['all_source_boxes_positive'] for b in boxes[1:]),
        nested_enclosures=all(a[0]<=b[0]<b[1]<=a[1] for a,b in zip(intervals[:2],intervals[1:3])) and direct[0]<=fine[0]<fine[1]<=direct[1],
        factorized_direct_agreement=all(abs(a-b)<=abs(a)*Decimal('1e-35') for a,b in zip(direct,fact)),
        positive_box_bound=fine[0]>Decimal('4.9366e-16') and fine[1]<Decimal('5.2311e-15'),
        four_sign_boxes=check['all_checks_pass'] and [v['status'] for v in check['certified_boxes']]==['positive','negative','positive','negative'],
        unresolved_preserved=[v['status'] for v in check['unresolved_larger_boxes']]==['unresolved','unresolved'])
    if not all(gates.values()):print(json.dumps(gates,indent=2));return 1
    paths=set(prior['hashes'])|set(REVIEWS)|set(BOXES)|set(check['input_sha256'])|{
        PRIOR,RESULT,CANDIDATE,CHECK,str(Path(__file__).resolve().relative_to(ROOT))}
    for b in boxes:paths.update(b['input_sha256'])
    snapshots={}
    for name in HEADS:
        dest=DEST/'snapshot-v1'/name;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as handle:handle.write((ROOT/name).read_bytes())
        snapshots[str(dest.relative_to(ROOT))]=sha(dest)
    report=dict(created_utc=datetime.now(timezone.utc).isoformat(),all_pass=True,gates=gates,
        hashes={p:sha(p) for p in sorted(paths)},snapshots=snapshots,
        scope='Integrity only: actual full LOCAL Euclidean pairing reviewed; one positive box certified. No global pairing, full coefficient sign or physical entropy.',
        local_actual_pairing_review_complete=True,global_pairing_proved=False,
        coefficient_sign_certified=False,negative_contribution_globally_bounded=False,
        full_graviton_exchange_proved=False,physical_entropy_computed=False,
        full_goal_complete=False,new_physics_claim=False)
    with REPORT.open('x') as handle:json.dump(report,handle,indent=2);handle.write('\n')
    print(json.dumps(dict(all_pass=True,hashes=len(paths),snapshots=len(snapshots)),indent=2));return 0

if __name__=='__main__':raise SystemExit(main())
