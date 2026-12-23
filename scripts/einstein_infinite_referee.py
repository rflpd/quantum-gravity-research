"""Isolated check of the 126 specified rows. Run with Python and python-flint.
Pass the packet path as argv[1] or use the assigned default. F encloses
the center value, J encloses every finite-coordinate derivative on the box.
The tail is fixed. The elliptic rows drop a common constant sqrt(y) after
differentiating. Each S row compares (uv)^1/4 times the reduced trace
against the reciprocal pair. The two level-one vacuum terms have opposite
spins and are grouped as total n=-2.
"""
if not __debug__:
    raise RuntimeError("Assertions must be enabled")
from math import comb, factorial
import json,sys,time
from flint import arb as A, arb_mat as M,ctx
start=time.monotonic()
ctx.dps=610

case=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'data/derived/einstein/infinite.json'))
p=case['points']
assert len(p)==126 and case['radius']=='1e-160' and case['extension']=='paired-ceil-64-v1'
r=A('1e-160')
b=A.pi()*2
a=A(21)/4
y=A(3).sqrt()/2
S=[(A(u)/v,A(w)/z) for u,v,w,z in [(3,4,3,4),(1,17,16,1),(1,17,8,1),(1,18,8,1),(1,8,1,8)]]
def sides(u,v):
    return [(u,v,(u*v).root(4)),(1/u,1/v,-1/(u*v).root(4))]
def lag(x,N,h):
    # On the first N+1 entries d/dx = negative strictly lower triangle of ones.
    # exp(H d/dx)-I has infinity norm <= 2*N*|H| when N*|H| < 1/2.
    prev=A(0); l=A(1); total=A(0); mx=A(0)
    for k in range(N+1):
        mx=mx.max(abs(l))
        if k%2:
            err=2*k*2*b*r*mx
            yield l,l+A(0,err),-2*b*(total+A(0,k*err))
        total+=l
        prev,l=l,((2*k+1+h-x)*l-(k+h)*prev)/(k+1)
assert 159*2*b*r < A(1)/2
# Independent coefficient check of both recurrences and their derivatives.
for h,N in [(0,159),(4,77)]:
    x=2*b*(A(p[0][0])-a)
    for k,(l,L,D) in zip(range(1,N+1,2),lag(x,N,h)):
        v=dv=A(0)
        for i in range(k,-1,-1):
            dv=dv*x+v
            v=v*x+A((-1)**i*comb(k+h,k-i))/factorial(i)
        assert l.overlaps(v) and D.overlaps(2*b*dv)
def rows(d,j,n,move):
    t=d-a
    T=t+A(0,r) if move else t
    w=n*(-b*d).exp()
    W=w*(-b*(T-t)).exp()
    for h,N in [(0,159),(4,77)]:
        f,g,gp=(2*j*j-t*t,2*j*j-T*T,-2*T) if h else (1,1,0)
        for l,L,D in lag(2*b*t,N,h):
            yield w*f*l,W*(g*D+(gp-b*g)*L)
    w=n*(-1)**j*(-b*y*t).exp()
    W=w*(-b*y*(T-t)).exp()
    yield w*(1/(2*y)-b*t),W*(-b-b*y*(1/(2*y)-b*T))
    def q(z):return (b*z)**2-b*z/y-1/(4*y*y)+(b*j)**2
    yield w*q(t),W*(2*b*b*T-b/y-b*y*q(T))
    for u,v in S:
        F=G=A(0)
        for U,V,c in sides(u,v):
            rate=b*(U+V)/2
            z=n*c/2*((-b/2*(U*(t+j)+V*(t-j))).exp()+(-b/2*(V*(t+j)+U*(t-j))).exp())
            F+=z
            G-=rate*z*(-rate*(T-t)).exp()
        yield F,G
F=[A(0)]*126
cols=[]
for s,j,n in p+[['0',0,1],['1',1,-2],['2',0,1]]:
    d=A(s)
    move=len(cols)<126
    if move:
        assert type(j)==type(n)==int and j>=0 and n>0 and (not j or n%2==0)
        assert d-r>=8 and d-r-j>=a
    f,g=zip(*rows(d,j,n,move))
    F=[x+z for x,z in zip(F,f)]
    if move:cols.append(g)
J=M(cols).transpose()
# Negative control: without the tail even varying the full box cannot
# zero the (1/18,8) row of this packet.
assert abs(F[124])-r*sum(abs(J[124,k]) for k in range(126))>A('1e126')
print('Without tail, absolute (1/18,8) residual exceeds 1e126 throughout box.')
# M_j <= 2 exp(21 sqrt(j)) per sign. For j>=948:
# 4 pi t <=14j, Laguerre recurrence gives |L_k| <= (20j)^k
# by induction (both alpha), |2j^2-t^2|<=6j^2. The two elliptic
# polynomials are <=1000j^2. Exponential factors are <= exp(-5j).
# The spare powers in (20j)^159 absorb j^2 for angular and elliptic rows.
assert b*(2*a).sqrt()<21 and b*y>5 and 2*b*(1+A(2)/948)<14
def bound(K,rate,k,factor):
    # envelope factor * exp(21 sqrt(j)-rate*j) (20j)^k, concave log
    s=A(K).sqrt()
    ratio=(21/(2*s)-rate+A(k)/K).exp()
    assert ratio<1
    return factor*(21*s-rate*K).exp()*(20*A(K))**k/(1-ratio)
e=bound(948,A(5),159,4000)
for i in range(121):F[i]+=A(0,e)
# Per sign the thermal factor is exp(-b*h*j-b*(U+V)/sqrt(j)).
# The first omitted j is K. Each orientation has its own absolute bound.
terms=[]
for i,(u,v) in enumerate(S,121):
    for U,V,c in sides(u,v):
        assert abs(c)<4
        for h in [U,V]:
            K=948 if h>A('0.4') else (4400 if h>A('0.1') else 9600)
            F[i]+=A(0,bound(K,b*h,0,8))
            if K>948:terms.append((i,K,c,-b*(U+V),(-b*h*948).exp(),(-b*h).exp()))
print('start sum',time.monotonic()-start,flush=True)
terms=[list(v) for v in terms]
for j in range(948,9600):
    D=(2*j/a).sqrt()
    m=(b*a*D).exp()/(64*D)
    n=m+A("0.5","0.5")  # encloses ceil(m), including integral m
    inv=A(j).rsqrt()
    for row in terms:
        i,K,c,h,power,step=row
        if j<K:
            F[i]+=n*c*power*(h*inv).exp()
            row[4]*=step
print('tail',time.monotonic()-start,[x.str(4) for x in F[-7:]],flush=True)
# B is a fixed dyadic matrix. Its quality is certified by q alone.
# The map x -> x-BF(x) is a contraction into the box if d+q*r<r.
# q<1 implies BJ(center) invertible, hence B invertible.
B=J.mid().inv().mid()
print('inverse',time.monotonic()-start,flush=True)
res=B*M(126,1,F)
E=B*J
def norm(z):
    assert all(x.is_finite() for x in z)
    return max(x.abs_upper() for x in z)
d=norm(res)
q=norm([sum(abs(x-int(i==k)) for k,x in enumerate(row)) for i,row in enumerate(E.tolist())])
print('defect',d.str(8),'q',q.str(8),'elapsed',time.monotonic()-start)
assert q<1 and d+q*r<r
assert d<A('5.59e-276') and q<A('1.40e-81')
print('PASS')
