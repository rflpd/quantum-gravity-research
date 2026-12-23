"""Search for a finite primal spectrum or a separating polynomial.

Double precision is used only for proposing atoms or coefficients.
Recheck candidates with the separate certificate verifier.
"""
import argparse
from math import ceil
from pathlib import Path
import json
import time

import numpy as np
from scipy.optimize import linprog
from flint import arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parents[1]/'data/derived/spin-pilot'


def laguerre(x,alpha,limit):
    prev,cur=arb(1),1+alpha-x
    out=[]
    for j in range(1,limit+1):
        if j%2:
            out.append(cur)
        prev,cur=cur,((2*j+1+alpha-x)*cur-(j+alpha)*prev)/(j+1)
    return out


def features(delta,j,p):
    t=delta-arb(21)/4
    x=4*arb.pi()*t
    return laguerre(x,0,2*p-1)+[(2*j*j-t*t)*v for v in laguerre(x,4,p-3)]


def vacuum(p):
    q=(-2*arb.pi()).exp()
    return [a-2*q*b+q*q*c for a,b,c in zip(features(arb(0),0,p),
            features(arb(1),1,p),features(arb(2),0,p),strict=True)]


def whiten(rows):
    # Cholesky on the row Gram matrix of the transposed feature table.
    # Unlike the certificates, this is only numerical preconditioning.
    m=arb_mat(rows).transpose()
    gram=(m*m.transpose()).mid()
    n=m.nrows()
    lower=arb_mat(n,n)
    for i in range(n):
        for j in range(i+1):
            v=gram[i,j]-sum(lower[i,k]*lower[j,k] for k in range(j))
            if i==j:
                if not v>0:
                    raise ArithmeticError(('conditioning',i))
                lower[i,j]=v.sqrt().mid()
            else:
                lower[i,j]=(v/lower[j,j]).mid()
    inv=lower.inv().mid()
    vals=(inv*m).transpose()
    table=np.array([[float(z) for z in r] for r in vals.tolist()])
    norms=np.linalg.norm(table,axis=1)
    if not np.all(np.isfinite(norms)) or np.min(norms)<=0:
        raise ArithmeticError('nonfinite')
    return table/norms[:,None],inv


def grid(p,den,restricted,relax):
    coords=[]
    for i in range(8*den,(p+16)*den+1):
        cap=(i-1)//den
        coords.append((i,0))
        if i>=9*den or not restricted:
            coords.append((i,i if relax else cap*den))
    return coords


def trial(p,den,restricted,relax=False,dense=1,grid_fn=grid):
    ctx.dps=5*p+80
    coords=grid_fn(p,den,restricted,relax)
    if dense>1:
        if relax:
            raise ValueError('integer refinement only')
        den*=dense
        coords=[(i*dense,j*dense) for i,j in coords]
        for i in range((9 if restricted else 8)*den,20*den):
            if i%dense:
                coords.append((i,((i-1)//den)*den))
    rows=[vacuum(p)]
    for i,j in coords:
        d=arb(i)/den
        distance=(d-arb(21)/4).sqrt()-(arb(21)/4).sqrt()
        scale=(-2*arb.pi()*distance*distance).exp()
        rows.append([(v*scale).mid() for v in features(d,arb(j)/den,p)])
    a,inv=whiten(rows)
    n=a.shape[1]
    out=dict(P=p,den=den,restricted=restricted,relax=relax,grid=len(coords))
    options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9)
    primal=linprog(np.ones(len(coords)),A_eq=a[1:].T,b_eq=-a[0],method='highs-ds',options=options)
    out['primal_status']=primal.message
    if primal.success:
        idx=np.flatnonzero(primal.x>0)
        out.update(support=[coords[k] for k in idx],rank=n,
                   smallest=float(min(primal.x[idx])),residual=float(np.max(np.abs(primal.eqlin.residual))))
        return out
    dual=linprog(np.r_[np.zeros(n),-1],A_ub=np.c_[-a,np.ones(len(a))],b_ub=np.zeros(len(a)),
                 bounds=[(-1,1)]*n+[(0,None)],method='highs-ds',options=options)
    out['dual_status']=dual.message
    if dual.success and dual.x[-1]>0:
        coeff=inv.transpose()*arb_mat([[arb(float(v))] for v in dual.x[:-1]])
        out.update(margin=float(dual.x[-1]),coeff=[v[0].mid().str(ctx.dps-10,radius=False)
                                                    for v in coeff.tolist()])
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('p',type=int,choices=[20,40,80])
    parser.add_argument('den',type=int)
    parser.add_argument('case',choices=['control','band'])
    parser.add_argument('--relax',action='store_true')
    parser.add_argument('--dense',type=int,default=1)
    args=parser.parse_args()
    ROOT.mkdir(exist_ok=True)
    name=f'{args.case}-{args.p}-{args.den}'+('-relax' if args.relax else '')
    if args.dense>1:
        name+=f'-dense{args.dense}'
    start=time.monotonic()
    r=trial(args.p,args.den,args.case=='band',args.relax,args.dense)
    print(name,{k:v for k,v in r.items() if k not in ('support','coeff')},len(r.get('support',[])),
          round(time.monotonic()-start,3),flush=True)
    (ROOT/(name+'.json')).write_text(json.dumps(r,indent=2)+'\n')
