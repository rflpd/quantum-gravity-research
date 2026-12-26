"""E46 finite controls. Complete reflection-even angular derivatives through 21."""
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from flint import arb as R,ctx
from einstein_first_search import column,whiten,grid

MODES = [(0,199),(2,77)]+[(m,21-m) for m in range(4,21,2)]
SIZE = 3+sum((n+1)//2 for _,n in MODES)
DEN = 120


def support():
    # Above the band all small spins are useful. At high energies add
    # intermediate angular samples away from the two endpoints.
    for j in (0,1):
        yield 960,j
    for i in sorted(set(i for i,j in grid())):
        cap = (i-64)//12
        for j in sorted({0,1,2,3,cap//4,cap//2,3*cap//4,cap-1,cap}):
            if j<=cap:
                yield 10*i,j
    # Nodes close to the allowed twist floor are important for
    # the full angular tests. Use exact rational offsets, still strictly inside.
    for j in range(3,71):
        yield 120*j+631,j
    for i in range(100,280):
        for j in range(4,(i-64)//12):
            yield i*10,j
    for i in range(991,1100,2):
        for j in range(4):
            yield i,j


def search(folder):
    ctx.dps = 380
    p = 2*R.pi()
    q = (-p).exp()
    rows = [[x-2*q*y+q*q*z for x,y,z in zip(*[column(R(i),i%2,MODES)
                                                for i in range(3)],strict=True)]]
    pts = list(support())
    for i,j in pts:
        d = R(i)/DEN
        shift = (d-R(21)/4).sqrt()-(R(21)/4).sqrt()
        w = (-p*shift*shift).exp()
        rows.append([(w*v).mid() for v in column(d,j,MODES)])
    print('assembled',len(rows),SIZE,flush=True)
    A,_ = whiten(rows)
    print('whitened',flush=True)
    for j in (0,1):
        fit(folder,A,pts,j)


def fit(folder,A,pts,j):
    ids = [j]+list(range(2,len(pts)))
    X = A[np.array(ids)+1]
    opts = dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9,
                ipm_optimality_tolerance=1e-10)
    out = linprog(np.ones(len(X)),A_eq=X.T,b_eq=-A[0],method='highs-ipm',options=opts)
    print(j,out.message,flush=True)
    if not out.success:
        raise ArithmeticError(out.message)
    if np.count_nonzero(out.x>0)!=SIZE:
        raise ArithmeticError('non-square support')

    nodes = [pts[ids[k]] for k in np.flatnonzero(out.x>0)]
    print(len(nodes),nodes[:3],flush=True)
    with (folder/f'angular-nodes-{j}.json').open('x') as f:
        json.dump(nodes,f)


if __name__=='__main__':
    folder = Path(sys.argv[1])
    if len(sys.argv)==2:
        search(folder)
    else:
        from einstein_first_integer import solve
        j = int(sys.argv[2])
        solve(folder/f'angular-nodes-{j}.json',folder/f'angular-{j}.json',DEN,MODES)
