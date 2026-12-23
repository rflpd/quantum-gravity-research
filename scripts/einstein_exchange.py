"""E13. Try nearby levels against the full projected equations."""
import json
import sys
from pathlib import Path
from flint import arb as R,arb_mat as M,ctx
from einstein_correlated import ROOT,LONG
from einstein_image_referee import VAC,base,projected,verify,ORDER


def matrix(levels,n):
    ctx.dps = 350
    p = 2*R.pi()
    points = VAC+levels
    scale = [(2*p*(R(21)*(i-63)/48).sqrt()).exp().mid() for i,j in levels]
    rows = list(zip(*(base(i,j,p) for i,j in points)))
    nodes = [(x/2,w) for x,w in (R.legendre_p_root(n,k,weight=True) for k in range(n//2))]
    for k in LONG:
        rows.extend(projected(points,nodes,R(k)/40,p))
    a = M([[v*s for v,s in zip(row[3:],scale,strict=True)] for row in rows])
    b = M([[-row[0]+2*row[1]-row[2]] for row in rows])
    return a,b,scale


def nearby(old):
    return sorted({(i+h,j) for i,j in old for h in (-1,1)
                   if i+h>=max(96,63+12*j)}-set(old))


def propose(old,path):
    import numpy as np
    from scipy.optimize import linprog
    ext = nearby(old)
    a,b,_ = matrix(old+ext,640)
    m = len(old)
    lhs = M([r[:m] for r in a.tolist()])
    rhs = M([[v]+r[m:] for v,r in zip(b.entries(),a.tolist(),strict=True)])
    tab = np.array(lhs.mid().solve(rhs.mid(),algorithm='approx').tolist(),dtype=float)
    y,u = tab[:,0],tab[:,1:]
    u /= np.max(np.abs(u),axis=0)
    print('trial levels',len(ext),flush=True)
    chosen = None
    for j,col in enumerate(u.T):
        if not np.any(col>0):
            continue
        ratios = np.divide(y,col,out=np.full(m,np.inf),where=col>0)
        i = ratios.argmin()
        if ratios[i]>0 and np.all(np.delete(y-ratios[i]*col,i)>0):
            chosen = old[:i]+old[i+1:]+[ext[j]]
            break
    if chosen is None:
        print('no single exchange proposed',flush=True)
        res = linprog(np.ones(len(ext)),A_ub=u,b_ub=y,method='highs-ds',
                      options={'primal_feasibility_tolerance':1e-10})
        if not res.success:
            raise ArithmeticError(res.message)
        chosen = [old[i] for i in np.flatnonzero(res.slack>0)]
        chosen += [ext[i] for i in np.flatnonzero(res.x>0)]
    if len(chosen)!=m:
        raise ArithmeticError(('not square',len(chosen)))
    print('out',sorted(set(old)-set(chosen)),'in',sorted(set(chosen)-set(old)))
    with path.open('x') as f:
        json.dump(dict(ks=LONG,points=sorted(chosen)),f,indent=2)
        f.write('\n')


def validate(old,data):
    levels = list(map(tuple,data['points']))
    if (len(levels)!=167 or len(set(levels))!=167 or tuple(data['ks'])!=LONG
            or not set(levels)<=set(old+nearby(old))):
        raise ValueError('invalid exchange')
    a,b,scale = matrix(levels,ORDER)
    verify(a,b,levels,scale)


if __name__=='__main__':
    old = list(map(tuple,json.loads((ROOT/'shared-15.json').read_text())['points']))
    if len(sys.argv)>1:
        propose(old,Path(sys.argv[1]))
    else:
        validate(old,json.loads((ROOT/'exchange.json').read_text()))
