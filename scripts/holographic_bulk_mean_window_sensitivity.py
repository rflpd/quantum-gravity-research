#!/usr/bin/env python3
"""Reuse frozen fields to diagnose radial/spatial truncation sensitivity."""
import json
import os
from pathlib import Path
import time

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
             'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','BLIS_NUM_THREADS'):
    os.environ.setdefault(name,'1')

import numpy as np
from scipy.special import expit
import holographic_bulk_radial_product as product
from holographic_bulk_mean_rectangular import boundary, reverse_spatial
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-mean-window-sensitivity-v1'


def main():
    start=time.monotonic()
    original=product.ORIGINAL/'report.json'; processed=product.OUTPUT/'report.json'
    dr=json.loads(original.read_text()); pr=json.loads(processed.read_text())
    if not dr['all_pass'] or not pr['all_pass']:
        raise RuntimeError('Passed completed original and product runs required')
    if not product.verify(pr['inputs']) or not product.verify(dr['inputs']):
        raise RuntimeError('Inputs changed')
    source=product.ORIGINAL/'stress-L48-n12.npz'
    if product.sha(source)!=dr['artifacts'][source.name]: raise RuntimeError('Changed field array')
    names=['scripts/holographic_bulk_mean_window_sensitivity.py',
           'docs/holographic_bulk_mean_window_sensitivity_protocol_20261024.md',
           'scripts/holographic_bulk_radial_product.py',
           'scripts/holographic_bulk_mean_rectangular.py',
           str(original.relative_to(ROOT)),str(processed.relative_to(ROOT)),
           str(source.relative_to(ROOT))]
    before={p:product.sha(ROOT/p) for p in names}
    OUT.mkdir(exist_ok=False)
    with np.load(source,allow_pickle=False) as data:
        A0=data['ket'];z0=data['z'];w0=data['w']
        x,y=data['coords_x'],data['coords_y'];hx,hy=float(data['hx']),float(data['hy'])
    z,w,M,_=product.rule(12)
    if not np.allclose(z,z0,rtol=0,atol=1e-14) or not np.allclose(w,w0,rtol=0,atol=1e-14):
        raise RuntimeError('Radial grid differs')
    rows=[]
    rr=np.hypot(x[:,None],y[None,:])
    for Z,inner,outer in ((4.,4.,6.),(3.2,4.,6.),(1.6,4.,6.),(4.,3.,5.),(4.,2.,4.)):
        keep=z<Z;n=int(np.sum(keep))
        if Z not in product.PANELS or n%12: raise ValueError('Must retain complete radial panels')
        t=(rr-inner)/(outer-inner);safe=np.where((t>0)&(t<1),t,.5)
        mask=np.where(t<=0,1.,np.where(t>=1,0.,expit(1/safe-1/(1-safe))))
        A=A0[:n]*mask
        PB=A[:,[2,1,0],:,::-1].copy()
        MA=(M[:n,:n] @ PB.reshape(n,-1)).reshape(A.shape)
        radial=-product.KAPPA*hx*hy*float(np.einsum('icxy,icxy->c',A,MA,optimize=True) @ [1.,2.,1.])
        Q=product.KAPPA*np.einsum('i,icxy->cxy',w[:n]*z[:n],reverse_spatial(A),optimize=True)
        bs={str(L):boundary(Q,L,hx,hy) for L in (32,64)}
        totals={L:radial+b['real'] for L,b in bs.items()}
        row={'z_max':Z,'window_inner':inner,'window_outer':outer,'radial_nodes':n,
             'radial':radial,'boundary':bs,'completed':totals,
             'cancellation_ratio':(abs(radial)+abs(bs['64']['real']))/max(abs(totals['64']),1e-300)}
        rows.append(row)
        write(OUT/f'case-{len(rows):02}.json',row)
        print(json.dumps(row),flush=True)
        del A,PB,MA,Q
    baseline=rows[0]
    expected=next(r for r in pr['rows'] if r['scalar_period']==48 and r['radial_order']==12)
    replay={'radial':product.rel(baseline['radial'],expected['product_radial'])}
    for L in ('32','64'):
        replay['boundary_'+L]=product.rel(baseline['boundary'][L]['real'],expected['boundary'][L]['real'])
        replay['completed_'+L]=product.rel(baseline['completed'][L],expected['product_completed'][L])
    comparisons=[{'z_max':r['z_max'],'window_inner':r['window_inner'],'window_outer':r['window_outer'],
                  'radial_change':r['radial']-baseline['radial'],
                  'boundary_change':r['boundary']['64']['real']-baseline['boundary']['64']['real'],
                  'total_change':r['completed']['64']-baseline['completed']['64'],
                  'relative_difference':product.rel(r['completed']['64'],baseline['completed']['64'])}
                 for r in rows[1:]]
    gates={'finite':all(np.isfinite(v) for r in rows for v in r['completed'].values()),
           'boundary_reality':all(abs(b['imag'])/(1+abs(b['real']))<1e-10 for r in rows for b in r['boundary'].values()),
           'baseline_replay':all(v<1e-10 for v in replay.values()),
           'inputs_unchanged':product.verify(before)}
    report={'inputs':before,'rows':rows,'comparisons':comparisons,'baseline_replay':replay,
            'gates':gates,'all_pass':all(gates.values()),'seconds':time.monotonic()-start,
            'artifacts':{p.name:product.sha(p) for p in sorted(OUT.iterdir()) if p.is_file()},
            'scope':'Inward finite-window comparisons, not bounds on exterior tails',
            'global_error_certified':False,'entropy_complete':False}
    write(OUT/'report.json',report)
    print(json.dumps({k:v for k,v in report.items() if k not in ('inputs','rows','artifacts')}),flush=True)
    if not report['all_pass']: raise SystemExit(1)


if __name__=='__main__': main()
