"""E49 numerical proposals, without any acceptance decisions."""
from pathlib import Path
from functools import lru_cache
import json
import argparse
import numpy as np
from scipy.optimize import linprog
from flint import arb as R, ctx
from einstein_angular_search import MODES,DEN,support
from einstein_first_search import column,whiten

PREFIX = (159,77,13,9,5)
BASE = [k for k,(m,n) in enumerate((m,n) for m,stop in MODES for n in range(1,stop+1,2))
        if m<=8 and n<=PREFIX[m//2]]
EXTRA = [k for k in range(184) if k not in BASE]
SIZE = 228


def points():
    # Fill all interior nodes through the region where the lower ranks apply.
    return list(dict.fromkeys(list(support())+
                [(d,j) for d in range(2790,5100,45) for j in range(4,(d-631)//120+1)]))


@lru_cache(None)
def phases(j,prec):
    p = 2*R.pi()
    rows = []
    for b in (R(5)/8,R(3)/4):
        for k in range(21):
            if b==R(3)/4 and k==0:
                continue
            x = R(k)/40
            den = x*x+b*b
            rows.append(((p*j*x).cos(),(p*j*x/den).cos()/den.sqrt(),p*(1-b),p*(1-b/den)))
    return rows


def orbit(d,j,deriv=False):
    t = d-R(21)/4
    p = 2*R.pi()
    return [(u-p if deriv else 1)*a*(u*t).exp()-(v-p if deriv else 1)*b*(v*t).exp()
            for a,b,u,v in phases(j,ctx.prec)]


def raw(d,j):
    v = column(d,j,MODES)
    return [v[k] for k in BASE]+v[-3:]+orbit(d,j)+[v[k] for k in EXTRA]


def build(folder):
    ctx.dps = 260
    p = 2*R.pi()
    q = (-p).exp()
    rows = [[x-2*q*y+q*q*z for x,y,z in zip(raw(R(0),0),raw(R(1),1),raw(R(2),0),strict=True)]]
    pts = points()
    for i,j in pts:
        d = R(i)/DEN
        shift = (d-R(21)/4).sqrt()-(R(21)/4).sqrt()
        w = (-p*shift*shift).exp()
        rows.append([(w*v).mid() for v in raw(d,j)])
    print('assembled',len(pts),len(rows[0]),flush=True)
    table,_ = whiten(rows)
    np.save(folder/'orbit.npy',table)


def repair(X,target,k):
    """Dual simplex with an auxiliary cost zero on the initial basis."""
    if len(k)!=len(target):
        raise ArithmeticError('non-square basis')
    k = k.copy()
    c = np.ones(len(X))
    c[k] = 0
    eye = np.eye(len(target))
    for _ in range(800):
        B = X[k]
        w = np.linalg.solve(B.T,target)
        if min(w)>0:
            return sorted(k)
        i = w.argmin()
        h = X@np.linalg.solve(B,eye[i])
        h[k] = 0
        use = np.flatnonzero(h<-1e-8)
        if not len(use):
            raise ArithmeticError('no stable pivot')
        entering = use[np.argmin(c[use]/-h[use])]
        h[k[i]] = 1
        c = np.maximum(0,c+c[entering]/(-h[entering])*h)
        k[i] = entering
        c[k] = 0
    raise ArithmeticError('pivot limit')


def fit(folder,j):
    original = np.load(folder/'orbit.npy')
    table = original/np.linalg.norm(original,axis=1)[:,None]
    pts = points()
    ids = [j]+list(range(2,len(pts)))
    X = table[np.array(ids)+1]
    opts = dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9,
                ipm_optimality_tolerance=1e-10,time_limit=140)
    out = linprog(np.ones(len(X)),A_eq=X.T,b_eq=-table[0],method='highs-ipm',options=opts)
    if not out.success:
        raise ArithmeticError(out.message)
    basis = repair(original[np.array(ids)+1],-original[0],np.flatnonzero(out.x>0))
    nodes = [pts[ids[k]] for k in basis]
    with (folder/f'orbit-nodes-{j}.json').open('x') as f:
        json.dump(nodes,f)


def floor_sum(stop=600):
    """Proposal only. The checker recomputes the tower and its remainder."""
    old = ctx.dps
    ctx.dps = 820
    p = 2*R.pi()
    out = [R(0)]*SIZE
    for j in range(stop):
        if j==200:
            ctx.dps = 500
        if j==400:
            ctx.dps = 280
        for k in range(10,14):
            d = R(j+k)
            weight = (2 if j else 1)*(-p*d).exp()
            vals = raw(d,j)
            with ctx.workdps(820):
                out = [x+y*weight for x,y in zip(out,vals,strict=True)]
    ctx.dps = old
    return out


def integer(folder,spin,background):
    from einstein_first_integer import solve
    ctx.dps = 1550
    order = BASE+list(range(184,228))+EXTRA
    terms = [None]*SIZE
    for i,v in zip(order,background,strict=True):
        terms[i] = R(v).mid()
    solve(folder/f'orbit-nodes-{spin}.json',folder/f'orbit-{spin}.json',
          DEN,MODES,orbit,terms)


if __name__=='__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder',type=Path)
    ap.add_argument('--search',action='store_true',help='Generate new nodes before solving')
    ap.add_argument('--spin',type=int,choices=(0,1))
    args = ap.parse_args()
    spins = (0,1) if args.spin is None else (args.spin,)
    if args.search:
        build(args.folder)
        for spin in spins:
            fit(args.folder,spin)
    ctx.dps = 850
    background = [x.mid().str(810,radius=False) for x in floor_sum()]
    for spin in spins:
        integer(args.folder,spin,background)
