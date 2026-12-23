"""Finite spin tests for a prescribed isolated first scalar at dimension 8."""
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from flint import arb as R,arb_mat as M,ctx
from modular_spin_pilot import features,whiten
from modular_gap_search import vector


def points(dense,full,paired):
    den = 12*dense
    yield 8*den,0
    if paired:
        for j in (1,2):
            yield 8*den,j
    for i in range(99*dense+1,96*den+1):
        if i>20*den and i%dense:
            continue
        cap = (i-63*dense)//den
        for j in ([0,1,cap-1,cap] if full else [0,cap]):
            yield i,j


def search(full,paired,dense):
    ctx.dps = 640
    p = 2*R.pi()
    q = (-p).exp()
    def column(d,j):
        return vector(d,j,80,True) if full else features(d,j,80)
    rows = [[x-2*q*y+q*q*z for x,y,z in zip(*[column(R(i),i%2) for i in range(3)])]]
    grid = list(points(dense,full,paired))
    den = 12*dense
    for i,j in grid:
        d = R(i)/den
        shift = (d-R(21)/4).sqrt()-(R(21)/4).sqrt()
        w = (-p*shift*shift).exp()
        rows.append([(w*v).mid() for v in column(d,j)])
    a,inv = whiten(rows)
    n = a.shape[1]
    sv = np.linalg.svd(a,compute_uv=False)
    if not sv[-1]>0.99:
        raise ArithmeticError('conditioning')
    print('whitened',a.shape,sv[-1],flush=True)
    opts = dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9)
    res = linprog(np.ones(len(grid)),A_eq=a[1:].T,b_eq=-a[0],method='highs-ds',options=opts)
    out = dict(den=den,P=80,full=full,paired=paired,status=res.message)
    print(res.message,flush=True)
    if res.success:
        out['support'] = [[grid[k][0],grid[k][1]*den] for k in np.flatnonzero(res.x>0)]
        print('support',len(out['support']))
    else:
        dual = linprog(np.r_[np.zeros(n),-1],A_ub=np.c_[-a,np.ones(len(a))],
                       b_ub=np.zeros(len(a)),bounds=[(-1,1)]*n+[(0,None)],
                       method='highs-ds',options=opts)
        out['dual'] = dual.message
        if dual.success and dual.x[-1]>0:
            coeff = inv.transpose()*M([[R(float(x))] for x in dual.x[:-1]])
            out['coeff'] = [x.mid().str(ctx.dps-10,radius=False) for x in coeff.entries()]
            out['margin'] = float(dual.x[-1])
        print(dual.message,out.get('margin'))
    return out


if __name__=='__main__':
    result = search(sys.argv[1]=='ST',sys.argv[2]=='spins',int(sys.argv[3]))
    with Path(sys.argv[4]).open('x') as f:
        json.dump(result,f,indent=2)
        f.write('\n')
