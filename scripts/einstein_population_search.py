"""E52 single-window proposal. Always verify with the interval checker."""
import numpy as np
from scipy.optimize import linprog
from scipy.special import eval_genlaguerre
from scipy.linalg import qr,solve_triangular
from math import pi
import json
import sys
from math import comb, factorial
from flint import arb as R, arb_poly as P, ctx
from einstein_population import verify

# Convert a monomial column to degree 23 Bernstein coefficients.
bernN = np.array([[comb(i,j)/comb(23,j) for j in range(24)] for i in range(24)])


def table(signed=False,order=23,step=8):
    modes=[(m,n) for m in range(0,order+1,1 if signed else 2) for n in range((1+m)%2,order-m+1,2)]
    def column(t,j):
        return np.array([t**m*np.cos(m*np.arccos(np.clip(j/t,-1,1)))*eval_genlaguerre(n,2*m,4*pi*t) for m,n in modes]).T
    q=np.exp(-2*pi)
    vacuum=np.array([1,-q,-q,q*q])@column(np.array([0,1,1,2])-5.25,np.array([0,-1,1,0]))
    pts=[(t,j) for j in range(-25 if signed else 0,26) for t in np.arange(max(2.75,abs(j)),25.01,1/step)]
    pts.extend((t,t*np.cos(np.pi*i/64)) for t in [26,28,31,35,45,62,100,1000,1e4] for i in range(65))
    t,j=np.array(pts).T
    X=np.vstack((vacuum,column(t,j)))
    w=np.r_[1,(6/np.maximum(6,t))**(order-1)]
    Q,U=qr(X*w[:,None],mode='economic')
    norms=np.linalg.norm(Q,axis=1)
    A=Q/norms[:,None]
    return modes,t,j,A,U,w/norms

def prepare(sig,extended):
    ctx.dps=75
    T=P([0,1])
    modes,*_=table(True,step=4)
    Z=[]; J=[]; L=[]
    h,g=P([1]),T
    pol=[]; ang=[]
    for m in range(24):
        for n in range((1+m)%2,24-m,2):
            pol.append(P([comb(n+2*m,n-i)*(-4*R.pi())**i/factorial(i) for i in range(n+1)]))
            ang.append(h)
        h,g=g,2*T*g-h
    for j in range(-24,25):
        start=max(abs(j),2.75)
        edges=sorted({v for v in [start,3,3.25,3.5,3.75,4.25,4.75,5.25,5.75,6.25,6.75,7.25,7.75,8,9,10,11,12,13,14,16,18,20,22,25] if v>=start})
        if extended and start<9.75:
            edges.append(9.75)
            edges.sort()
        h,g=P([1]),P([j])
        H=[]
        for m in range(24):
            H.append(h)
            h,g=g,2*j*g-T*T*h
        rows=[H[m]*p for p,(m,n) in zip(pol,modes)]
        for a,b in zip(edges[:-1],edges[1:]):
            x=P([a,b-a])
            mat=np.array([[float(v[i]) for i in range(24)] for v in (f(x) for f in rows)]).T
            Z.append(bernN@mat)
            J.extend([j]*24)
            L.extend([a]*24)
    radial=np.array([[float(f[k]) for k in range(24)] for f in ((pol[i]*T**m)(T+25) for i,(m,n) in enumerate(modes))]).T
    for a in np.arange(-1,1,.25):
        x=P([a,0.25])
        vals=bernN@np.array([[float(v[i]) for i in range(24)] for v in (h(x) for h in ang)]).T
        Z.extend(radial*v for v in vals)
        J.extend([0]*576); L.extend([25]*576)
    Z=np.vstack(Z)
    _,_,_,Q,U,_ = table(sig,step=4)
    mask = np.array([sig or m%2==0 for m,n in modes])
    G = solve_triangular(U,Z[:,mask].T,trans='T').T
    G /= np.linalg.norm(G,axis=1)[:,None]
    return np.r_[Q[0:1],G],np.r_[100,J],np.r_[0,L],U


def solve(A):
    # restrict to a sparse set, add worst violations
    rng=np.random.default_rng(30)
    n=A.shape[1]
    keep=np.unique(np.r_[0,rng.integers(len(A),size=3*n)])
    for i in range(24):
        Z=A[keep]
        m=len(Z)
        res=linprog(np.r_[np.zeros(n),-1],A_ub=np.c_[-Z,np.ones(m)],b_ub=np.zeros(m),
                    bounds=(-1,1),method='highs-ipm',options={'time_limit':12,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        if not res.success or res.fun>-1e-9:
            print('stop',i,res.message[:16],res.fun,flush=True);return
        w=res.x[:-1]
        v=A@w
        print(i,len(keep),round(-res.fun,9),round(v.min(),10),flush=True)
        if v.min()>1e-9:return w
        idx=np.flatnonzero(v<0)
        if not len(idx):return w
        idx=idx[np.argsort(v[idx])]
        keep=np.unique(np.r_[keep,idx[:n],rng.choice(idx,size=min(n,len(idx)),replace=False)])


def propose(spin,lower,cut):
    # Reproduce the original two searches. The second added an edge at Δ=15.
    signed = spin!=0
    G,J,L,U = prepare(signed,cut>12)
    a,b = lower-5.25,cut-5.25
    if not (0<=spin<25 and 8<=lower<cut and
            (a<=spin or np.any(L==a)) and np.any(L==b)):
        raise ValueError('choose an interval with grid endpoints')
    keep = (J!=spin)|(L>=b)|(L<a)
    if not signed:
        keep &= J>=0
    w = solve(G[keep])
    if w is None:
        raise ArithmeticError('no certificate found')
    sol = solve_triangular(U,w)
    case = dict(spin=spin,cut=cut,lower=lower,signed=signed,coefficients=list(map(str,sol)))
    ctx.dps = 120
    verify(case)
    return case


if __name__=='__main__':
    case = propose(int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]))
    with open(sys.argv[4],'x') as f:
        json.dump(case,f,indent=2)
        f.write('\n')
