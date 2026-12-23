"""E11. Fourier bands and simultaneous S, ST rows, with a shared spectrum."""
from pathlib import Path
from functools import lru_cache
import json
import time
import sys
from flint import arb as R,acb as C,ctx
from einstein_low_spin import selfdual,V

ROOT = Path(__file__).resolve().parents[1]/'data/derived/einstein'
KERNEL = (3,4,1)  # twice (1+cos)^2
SHORT = (30,32)
LONG = tuple(range(17,31))+(32,)


@lru_cache(None)
def limits(k):
    with ctx.workdps(72):
        b = R(k)/40
        p = 2*R.pi()
        L = b+1/(4*b)
        a,g = R(21)/4,R(11)/4
        mass = L*(V(L)+selfdual()*(-p*g*(L-1)).exp())-V(1/L)
        def integrate(idx):
            def func(x,analytic):
                t = b*b+x*x
                if not t.real>0:
                    return C(R('nan'))
                y = b/t
                if idx<0:
                    f = (-p*g*(y-1/L)).exp()
                    if idx==-2:
                        f *= 2*(1+(p*x).cos())**2
                else:
                    q = (-p*y).exp()
                    f = ((p*a*y).exp()*(1-2*q*(p*x/t).cos()+q*q)
                         *(idx*p*x).cos())
                return f/t.sqrt(analytic=analytic)
            z = 2*C.integral(func,0,R(1)/2,abs_tol=R('1e-25'),rel_tol=R('1e-45')).real
            if not z.is_finite():
                raise ArithmeticError('quadrature')
            return z
        q = (-p*b).exp()
        centers = [integrate(j)-(p*a*b).exp()*v for j,v in enumerate([1+q*q,-q,0])]
        return centers,mass*integrate(-1),mass*integrate(-2)


def targets(ks):
    # Fixed high accuracy decimal targets only for proposing feasible examples.
    return [R(x.mid().str(43,radius=False)) for k in ks for x in limits(k)[0]]


def grid():
    # All low sectors and the extreme high spins of each parity.
    for i in range(96,12*96+1):
        if i>216 and i%2:
            continue
        top = (i-63)//12
        for j in sorted({0,1,2,3,4,top-1,top}):
            if j<=top:
                yield (i,j)


def low(d,j,ks):
    if j>2:
        return [R(0)]*(3*len(ks))
    p = 2*R.pi()
    a = R(21)/4
    row = [R(0)]*(3*len(ks))
    for i,k in enumerate(ks):
        row[3*i+j] = (p*(d-(d-a)*k/40)).exp()/(2 if j else 1)
    return row


def search(ks):
    import numpy as np
    from scipy.optimize import linprog
    from modular_spin_pilot import whiten
    from modular_gap_search import vector
    ctx.dps = 680
    p = 2*R.pi()
    q = (-p).exp()
    rows = [[x-2*q*y+q*q*z for x,y,z in zip(*[
            vector(R(d),d%2,80,True) for d in (0,1,2)])]+[-v for v in targets(ks)]]
    points = list(grid())
    for i,j in points:
        d = R(i)/12
        dist = (d-R(21)/4).sqrt()-(R(21)/4).sqrt()
        scale = (-p*dist*dist).exp()
        rows.append([(v*scale).mid() for v in vector(d,j,80,True)+low(d,j,ks)])
    print('whitening',len(rows),len(rows[0]),flush=True)
    a,_ = whiten(rows)
    sv = np.linalg.svd(a,compute_uv=False)
    if not sv[-1]>0.99:
        raise ArithmeticError("lost rank in whitening")
    print("singular values",sv[[0,-1]],flush=True)
    opts = dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9)
    res = linprog(np.ones(len(points)),A_eq=a[1:].T,b_eq=-a[0],method='highs-ds',options=opts)
    out = dict(ks=ks,status=res.message,grid=len(points))
    if res.success:
        out['points']=[points[i] for i in np.flatnonzero(res.x>0)]
    print(ks,res.message,len(out.get('points',[])),flush=True)
    return out


if __name__=='__main__':
    for k in (30,32):
        c,e,f = limits(k)
        print(k,[x.str(6) for x in c],e.str(6),f.str(6),(8*e/f).str(6),flush=True)
    if len(sys.argv)==3:
        now = time.monotonic()
        out = search(SHORT if sys.argv[1]=='short' else LONG)
        with Path(sys.argv[2]).open('x') as stream:
            json.dump(out,stream,indent=2)
            stream.write('\n')
        print('seconds',time.monotonic()-now)
