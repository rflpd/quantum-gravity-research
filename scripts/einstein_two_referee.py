"""Standalone isolated certificate check. Run with python-flint and assertions enabled.
The variables for crossing are s=4*pi*t and d=4*pi*J.
The variable for each tail coefficient is x=J^2/t^2.
"""
import json, time
from pathlib import Path
from flint import fmpz_poly
if not __debug__:
    raise RuntimeError("Enable assertions")
from flint import arb as R, arb_poly as Poly, ctx, fmpq
from math import comb, factorial
from fractions import Fraction
ctx.prec=512
def exact(s):
    q=Fraction(s)
    return R(fmpq(q.numerator,q.denominator))
a=json.loads((Path(__file__).resolve().parents[1]/'data/derived/einstein/two-cap.json').read_text())
D,T=a['d'],a['T']
assert len(a['rows'])==len(a['c'])
t=Poly([0,1]); pi=R.pi()
g=R(11)/4
H=max(m for m,n in a['rows'])//2
A=[Poly([]) for _ in range(H+1)]
C=[fmpz_poly([1]),fmpz_poly([1,-2])]
for k in range(2,H+1): C.append(2*C[1]*C[-1]-C[-2])
def membership(m,n):
    # Check (D_X + D_Y + m+n) on n! s^m C[m//2](d^2/s^2) L_n^(2m)(s)
    # in integer arithmetic. D_X is the Laguerre operator at alpha=-1/2.
    residual={}
    def add(i,j,v):
        residual[i,j]=residual.get((i,j),0)+v
    for k in range(m//2+1):
        for r in range(n+1):
            i,j=m-2*k+r,2*k
            v=int(C[m//2][k])*(-1)**r*comb(n+2*m,n-r)*(factorial(n)//factorial(r))
            add(i,j,(m+n-i-j)*v)
            if i: add(i-1,j,i*(i+2*j)*v)
            if j>=2: add(i+1,j-2,j*(j-1)*v)
    assert not any(residual.values())

for m,n in a['rows']:
    assert m>=0 and n>0 and (m+n)%2==1 and m%2==0
    membership(m,n)
print('odd eigenpolynomials checked',len(a['rows']))
C=[Poly([int(v) for v in poly]) for poly in C]
for (m,n),s in zip(a['rows'],a['c']):
    assert m%2==0 and n%2 and n+m<=D
    A[m//2]+=Poly([exact(s)*comb(n+2*m,n-i)*(-4*pi)**i/factorial(i) for i in range(n+1)])
def fixed(j):
    return sum(A[h]*sum(C[h][k]*j**(2*k)*t**(2*h-2*k) for k in range(h+1)) for h in range(H+1))
def weight(u):
    return (-2*pi*u).exp()
def evalrow(u,j,m,n):
    x=1-2*j*j/(u*u)
    b,c=R(1),x
    for i in range(m//2): b,c=c,2*x*c-b
    l,r=R(1),1+2*m-4*pi*u
    for k in range(1,n): l,r=r,((2*k+1+2*m-4*pi*u)*r-(k+2*m)*l)/(k+1)
    return u**m*b*r
V=R(0)
for i in (0,1):
    for k in (0,1):
        u=-R(21)/4+i+k
        v=sum(exact(s)*evalrow(u,i-k,m,n) for (m,n),s in zip(a['rows'],a['c']))
        assert v.overlaps(fixed(i-k)(u))
        V+=(-1)**(i+k)*weight(u)*v
print('vac',V.str(55))
F=fixed(2)
Q=F.derivative()-2*pi*F
def bern(p,n):
    return [sum(p[k]*comb(i,k)/comb(n,k) for k in range(i+1)) for i in range(n+1)]
assert T==15 and D==45 and H==6
B=[(A[h]*t**(2*h))(t+T) for h in range(H+1)]
tail=[sum(B[h][i]*C[h] for h in range(H+1)) for i in range(D+1)]
def certify(p,n,l,r,depth=0):
    assert p.degree()<=n and l<r
    b=bern(p(l+(r-l)*t),n)
    if all(x>0 for x in b): return 1,depth,min(b)
    if b[0]<0 or b[-1]<0 or depth>=65:
        raise ValueError(l,r,b[0],b[-1])
    mid=(l+r)/2
    a,d,m=certify(p,n,l,mid,depth+1)
    c,e,w=certify(p,n,mid,r,depth+1)
    return a+c,max(d,e),min(m,w)
def check(p,n,l,r):
    a,d,m=certify(p,n,R(l),R(r))
    return a,d,m.str(7)
for j in range(T):
    print('spin',j,check(fixed(j),D,max(g,j),T))
for i,p in enumerate(tail):
    print('tail',i,check(p,H,0,1))
print('negative derivative',check(-Q,D,g,3))
L=weight(R(3))*F(3)
assert L>0 and V<0
bound=-V/L
N=bound.floor().unique_fmpz()
assert N is not None and N*L < -V and (N+1)*L > -V
print('minimum',L.str(40),'ratio',bound.str(50),'integer',bound.floor().unique_fmpz())
print('cpu',time.process_time())
