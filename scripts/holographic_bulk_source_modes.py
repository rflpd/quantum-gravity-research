#!/usr/bin/env python3
"""Positive source Gram and basis-invariant prepared stress checks."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import hashlib
import multiprocessing
import time
import math
import numpy as np
from scipy.special import ndtr
from numpy.polynomial.legendre import leggauss
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter,GAP
from holographic_bulk_regulated_coincidence_refined import RefinedPreparation
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-source-modes-v1'
POINTS=((.06,.1,-.4),(.6,.2,-.35))
LEG_KEYS=('field','gradient','f','grad_f','U','grad_V','grad_W','lap_W')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def inputs():
    from holographic_bulk_regulated_coincidence import inputs as old
    result=old()
    for n in ('scripts/holographic_bulk_source_modes.py',
              'scripts/holographic_bulk_regulated_coincidence_refined.py',
              'docs/holographic_bulk_source_modes_protocol_20261024.md'):
        result[n]=sha(ROOT/n)
    return result


def gram(source,order=80):
    x,y,j=source_grid(source,2*source)
    ell=.16
    center=(y[:,None]+y[None,:])/2
    cdf=ndtr((-GAP-center)/(ell/math.sqrt(2)))
    u,w=leggauss(order)
    yy=-GAP+(u+1)*GAP/4
    ww=w*GAP/4
    for v,dv in zip(yy,ww):
        cdf+=dv*cap_filter(v)**2*np.exp(-(v-center)**2/ell**2)/(math.sqrt(math.pi)*ell)
    dist=(x[:,None]-x[None,:])**2+(y[:,None]-y[None,:])**2
    G=np.sqrt(j[:,None]*j[None,:])*np.exp(-dist/(4*ell**2))*cdf/(4*math.pi*ell**2)
    return G


def relative(x,y):
    return float(np.linalg.norm(np.asarray(x)-y)/max(np.linalg.norm(x),np.linalg.norm(y),1e-20))


def modes(source):
    G=gram(source)
    vals,V=np.linalg.eigh(G)
    ix=np.argsort(vals)[::-1]
    vals,V=vals[ix],V[:,ix]
    _,_,weights=source_grid(source,2*source)
    return vals,V,np.sqrt(weights)[:,None]*V,G


def case(task):
    source,point=task
    vals,V,coeff,G=modes(source)
    calc=RefinedPreparation(source=source,order=16,radial_order=36,transition=64)
    calc.initialize_point(*point,36)
    leg=calc.leg()
    N=len(vals)
    calc.weights[N:]=0
    direct=calc.polar(leg,leg)
    rows=[]
    for rank in sorted(set((16,32,64,N))):
        if rank>N:
            continue
        transformed={k:np.einsum('bn,...b->...n',coeff[:,:rank],np.asarray(leg[k])[...,:N]) for k in LEG_KEYS}
        calc.weights=np.ones(rank)
        value=calc.polar(transformed,transformed)
        rows.append({'rank':rank,'discarded_L2_trace':float(np.sum(vals[rank:])),
                     'discarded_L2_fraction':float(np.sum(vals[rank:])/np.sum(vals)),
                     'errors':{k:relative(value[k],direct[k]) for k in direct},
                     'total':value['total'].tolist(),'preparation':value['preparation'].tolist()})
    return {'source_order':source,'point':point,'modes':N,
            'gram_refinement':relative(G,gram(source,48)),
            'gram_symmetry':relative(G,G.T),'gram_eigen_reconstruction':relative(G,(V*vals)@V.T),
            'minimum_eigenvalue':float(vals[-1]),'maximum_eigenvalue':float(vals[0]),
            'full_source':{k:v.tolist() if isinstance(v,np.ndarray) else v for k,v in direct.items()},
            'ranks':rows,'source_inverse_error':leg['inverse_source_error']}


def main():
    start=time.monotonic()
    before=inputs()
    OUT.mkdir(parents=True,exist_ok=False)
    for source in (8,12):
        vals,V,coeff,G=modes(source)
        np.savez(OUT/f'modes-{source}.npz',eigenvalues=vals,vectors=V,coefficients=coeff,gram=G)
    tasks=[(source,point) for source in (8,12) for point in POINTS]
    with ProcessPoolExecutor(max_workers=4,mp_context=multiprocessing.get_context('fork')) as pool:
        futures=[pool.submit(case,t) for t in tasks]
        rows=[]
        for i,f in enumerate(futures):
            row=f.result(); rows.append(row); write(OUT/f'case-{i:02d}.json',row)
            print('Finished source-mode case',i,flush=True)
    gates={'gram_refinement':max(r['gram_refinement'] for r in rows)<1e-12,
           'gram_symmetry':max(r['gram_symmetry'] for r in rows)<1e-12,
           'gram_eigendecomposition':max(r['gram_eigen_reconstruction'] for r in rows)<1e-12,
           'gram_positive':all(r['minimum_eigenvalue']>=-1e-12*r['maximum_eigenvalue'] for r in rows),
           'full_tensor_basis':max(max(r['ranks'][-1]['errors'][k] for k in ('bulk','preparation','total')) for r in rows)<1e-11,
           'full_scalar_basis':max(r['ranks'][-1]['errors']['S'] for r in rows)<1e-11,
           'inputs_unchanged':before==inputs()}
    report={'inputs':before,'gates':gates,'all_pass':all(gates.values()),'workers':4,
            'seconds':time.monotonic()-start,
            'artifacts':{f.name:sha(f) for f in sorted(OUT.iterdir()) if f.is_file()},
            'scope':'Exact basis change for finite source quadrature; truncation diagnostic only',
            'truncation_certified':False,'integrated_response_evaluated':False,'entropy_complete':False}
    write(OUT/'report.json',report)
    print(report,flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
