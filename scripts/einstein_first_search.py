"""Find finite supports only. The lead and referee check them independently."""
from pathlib import Path
import argparse
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb as R, arb_mat as M, ctx
from modular_spin_pilot import whiten, laguerre

DEN = 12
BLOCKS = [(0,199),(2,77),(4,13),(6,9),(8,5)]
SIZE = sum((n+1)//2 for _,n in BLOCKS)+3


def column(d,j,blocks=BLOCKS,extras=True):
    t = d-R(21)/4
    p = 2*R.pi()
    prev,cur = R(1),2*j*j-t*t
    out = []
    for m,n in blocks:
        out.extend(prev*v for v in laguerre(2*p*t,2*m,n))
        prev,cur = cur,2*(2*j*j-t*t)*cur-t**4*prev
    if not extras:
        return out
    z = p*R(3).sqrt()
    a = (-1)**j*((p-z/2)*t).exp()
    out.extend([(p*t/4).exp()-R(4)/3*(-p*t/3).exp(),
                a*(1-z*t),a*((z*t)**2-2*z*t-1+(z*j)**2)])
    return out


def grid():
    for i in range(100,116*DEN+1):
        if i>12*DEN and i%(3 if i<=33*DEN else 4):
            continue
        cap = (i-64)//DEN
        for j in sorted({0,1,2,3,cap//2,cap-1,cap}):
            if j<=cap:
                yield i,j


def search(dest,case):
    separator = case=='separator'
    ctx.dps = 320 if separator else 380
    modes = [(0,159)]+BLOCKS[1:] if separator else BLOCKS
    p = 2*R.pi()
    q = (-p).exp()
    def col(d,j):
        return column(d,j,modes,not separator)
    rows = [[x-2*q*y+q*q*z for x,y,z in zip(col(R(0),0),col(R(1),1),
                                           col(R(2),0),strict=True)]]
    if separator:
        points = []
        for i in range(96,96*DEN+1):
            if i>144 and i%(3 if i<400 else 4):
                continue
            cap = (i-63)//DEN
            spins = [2] if i<99 else sorted({0,1,2,3,cap//2,cap-1,cap})
            points.extend((i,j) for j in spins if j<=cap)
    else:
        points = [(96,j) for j in range(3)]+list(grid())
    if case=='vector':
        points += [(R(i)/10,j) for i in range(991,1100,2) for j in range(4)]
    for i,j in points:
        d = R(i)/DEN
        shift = (d-R(21)/4).sqrt()-(R(21)/4).sqrt()
        weight = (-p*shift*shift).exp()
        rows.append([(weight*v).mid() for v in col(d,j)])
    table,inv = whiten(rows)
    if separator:
        n = table.shape[1]
        result = linprog(np.r_[np.zeros(n),-1],A_ub=np.c_[-table,np.ones(len(table))],
                         b_ub=np.zeros(len(table)),bounds=(-1,1),method='highs-ipm')
        if not result.success or result.fun>=-1e-7:
            raise ArithmeticError(result.message)
        vals = inv.transpose()*M(n,1,[R(float(v)) for v in result.x[:-1]])
        packet = dict(modes=modes,coefficients=[x.mid().str(ctx.dps-20,radius=False)
                                               for x in vals.entries()])
    else:
        opts = dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9)
        ids = [int(case=='vector')]+list(range(3,len(points)))
        X = table[np.array(ids)+1]
        if case=='vector':
            opts['ipm_optimality_tolerance'] = 1e-10
        method = 'highs-ipm' if case=='vector' else 'highs-ds'
        result = linprog(np.ones(len(ids)),A_eq=X.T,b_eq=-table[0],method=method,options=opts)
        if not result.success:
            raise ArithmeticError(result.message)
        scale = 10 if case=='vector' else 1
        nodes = [points[ids[k]] for k in np.flatnonzero(result.x>0)]
        packet = [[round(float(i)*scale),j] for i,j in nodes]
        if len(packet)!=SIZE:
            raise ArithmeticError('non-square support')
    with Path(dest).open('x') as f:
        json.dump(packet,f)


if __name__=='__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('case',choices=['scalar','vector','separator'])
    ap.add_argument('dest')
    args = ap.parse_args()
    search(args.dest,args.case)
