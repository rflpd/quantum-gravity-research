"""Standalone Arb contraction certificate. Run without -O, optional packet path."""
import sys, json, time
from flint import arb as A, arb_mat as M, ctx
if not __debug__: raise RuntimeError('enable assertions')
start=time.monotonic()
ctx.dps=760
data=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'data/derived/einstein/paired.json'))
r=A(data['radius'])
assert r>0
pts=[(A(x),j,n) for x,j,n in data['points']]
N=len(pts)
assert N==122
h=A(21)/4
P=2*A.pi()
y=A(3).sqrt()/2
box=[(x+A(0,r.upper()),j,n) for x,j,n in pts]
for x,j,n in box:
    assert type(j)==type(n)==int and j>=0 and n>0 and (j==0 or n%2==0)
    assert x>=8 and x-j>=h
print('domain OK',N)
vac=[(A(l+s),abs(l-s),(-1)**(l+s)) for l in (0,1) for s in (0,1)]

def thermal(t,n,b):
    a=n*b.sqrt()*(-P*b*t).exp()
    c=n/b.sqrt()*(-P*t/b).exp()
    return (a-c,P*(c/b-a*b))

def column(x,j,n):
    t=x-h
    w=n*(-P*x).exp()
    z=2*P*t
    for alpha,last,f,df in [(0,159,A(1),A(0)),(4,77,2*j*j-t*t,-2*t)]:
        prev,cur=A(0),A(1)
        for k in range(1,last+1):
            prev,cur=cur,((2*k-1+alpha-z)*cur-(k-1+alpha)*prev)/k
            if k%2:
                d=(k*cur-(k+alpha)*prev)/t
                yield w*f*cur,w*(f*d+(df-P*f)*cur)
    yield thermal(t,n,A(3)/4)
    v=n*(-1)**j*y.sqrt()*(-P*y*t).exp()
    q=1/(2*y)-P*t
    H=q*q-1/(2*y*y)+(P*j)**2
    yield v*q,-P*v*(1+y*q)
    yield v*H,-P*v*(2*q+y*H)

def matrices(points):
    cols=[list(column(*p)) for p in points]
    return [M([[pair[i] for pair in row] for row in zip(*cols)]) for i in (0,1)]

def ones(k): return M(k,1,[1]*k)
V,_=matrices(vac)
B,D=matrices(pts)
F=B*ones(N)+V*ones(4)
_,DB=matrices(box)
print('assembled',time.monotonic()-start)
# R is a fixed dyadic matrix. Its suitability follows from the norm test.
R=D.mid().inv().mid()
I=M(N,N,[int(i==j) for i in range(N) for j in range(N)])
E=I-R*DB
a=max(v.abs_upper() for v in (R*F).entries())
q=max(sum(v.abs_upper() for v in row).upper() for row in E.tolist())
print('Newton displacement <=',a.str(8),'Lipschitz <=',q.str(8))
print('fraction of box <=',(a/r+q).str(8))
assert a/r+q<1
print('unique root in box',time.monotonic()-start)
for b in (A(1)/2,A(2)/3):
    v=sum(thermal(x-h,n,b)[0] for x,j,n in vac+box)
    print('reduced S(b)-S(1/b), b =',b.str(8),v.str(18))
    assert abs(v)>0
print('seconds',time.monotonic()-start)
