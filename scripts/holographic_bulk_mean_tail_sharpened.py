#!/usr/bin/env python3
"""Evaluate reviewed sharper mask constants without generating fields."""
import json,math,hashlib
from pathlib import Path
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'data/derived/holographic-bulk-mean-tail-feasibility-v2/report.json'
OUT=ROOT/'data/derived/holographic-bulk-mean-tail-sharpened-v1'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def relative(a,b):return float(abs(a-b)/max(abs(a),abs(b),mp.mpf('1e-100')))

def main():
    names=['scripts/holographic_bulk_mean_tail_sharpened.py',
           'docs/holographic_bulk_mean_tail_sharpened_protocol_20261024.md',
           'docs/holographic_bulk_mean_tail_review_20261024.md',
           str(SOURCE.relative_to(ROOT))]
    before={p:sha(ROOT/p) for p in names}
    original=json.loads(SOURCE.read_text())
    if not original['all_pass']:raise RuntimeError('Passed v2 arithmetic required')
    OUT.mkdir(exist_ok=False)
    mp.mp.dps=60
    J=mp.mpf(original['J_source8_high_precision']);R=mp.mpf('.4');kappa=8*mp.pi
    c0=6*mp.sqrt(mp.pi);c1=mp.sqrt(10*mp.pi);c1old=4*mp.sqrt(20*mp.pi)
    def fixed(Z):
        b=mp.mpf(Z)-R
        M=J/mp.pi*(mp.mpf(7)/(4*b**3)+9*R/(4*b**4)+4*R**2/(5*b**5))
        G=J/mp.pi*(mp.mpf(15)/(2*b**4)+53*R/(5*b**5)+4*R**2/b**6)
        return M,G
    etas={};replay=[]
    for row in original['rows']:
        Z,family=row['Z'],row['family']
        old=mp.mpf(row['integrals']['eta'])
        if family=='global':
            eta=old-3*kappa*mp.mpf(row['integrals']['N'])
        else:
            M,G=fixed(Z);eta=kappa*(c0*G+c1*M)
            replay.append({'Z':Z,'old_eta_relative':relative(kappa*(c0*G+c1old*M),old),
                           'N_relative':relative(c0*M,mp.mpf(row['integrals']['N']))})
        etas[(family,Z)]=eta
    rows=[]
    for old in original['rows']:
        family,Z=old['family'],old['Z'];eta=etas[(family,Z)]
        D=mp.mpf(original['proxies']['D4_proxy'])+etas[(family,4)]-eta
        boundary=(2*D*eta+eta**2)/(2*kappa)
        total=mp.mpf(old['conditional_volume_bound'])+boundary
        rows.append({'family':family,'Z':Z,'eta':float(eta),'conditional_Dret':float(D),
                     'conditional_volume_bound':old['conditional_volume_bound'],
                     'conditional_boundary_bound':float(boundary),'conditional_total_bound':float(total),
                     'previous_conditional_total':old['conditional_total_bound'],
                     'conditional_target_1e_8_met':bool(total<mp.mpf('1e-8')),
                     'certified_for_true_fields':False})
    gates={'closed_form_replay':max(v for r in replay for k,v in r.items() if k!='Z')<1e-12,
           'positive_eta':all(r['eta']>0 for r in rows),
           'bounds_not_increased':all(r['conditional_total_bound']<=r['previous_conditional_total'] for r in rows),
           'inputs_unchanged':all(sha(ROOT/p)==h for p,h in before.items())}
    report={'inputs':before,'rows':rows,'closed_form_replay':replay,'gates':gates,'all_pass':all(gates.values()),
            'Cchi_used':1,'c0_used':float(c0),'c1_used':float(c1),
            'scope':'Conditional usefulness of reviewed sharper mask constants; no new fields or certified error',
            'outward_fields_computed':False,'global_error_certified':False,'entropy_complete':False}
    with (OUT/'report.json').open('x') as f:json.dump(report,f,indent=2);f.write('\n')
    print(json.dumps({'gates':gates,'rows':rows},indent=2))
    if not report['all_pass']:raise SystemExit(1)

if __name__=='__main__':main()
