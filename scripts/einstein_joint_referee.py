"""Standalone python-flint certificate. Run with assertions enabled."""
import json, sys, hashlib
from fractions import Fraction as Q
from flint import arb as A, arb_mat as M, ctx
if not __debug__: raise RuntimeError("Enable assertions")
raw=open(sys.argv[1] if len(sys.argv)>1 else 'data/derived/einstein/joint.json','rb').read()
print('sha256',hashlib.sha256(raw).hexdigest())
assert hashlib.sha256(raw).hexdigest()=='57f3f769884df5796cb5d3f6156e933297a1febcb3846971cc0ad40999ea70c7'
case=json.loads(raw)
p=case['points']
N=len(p)
r=Q(case['radius'])
assert r==Q('1e-350') and N==126
indices=[]
count=0
for i,(d,j,n) in enumerate(p):
    assert type(j)==type(n)==int and j>=0 and n>0 and (not j or n%2==0)
    lo,hi=Q(d)-r,Q(d)+r
    assert lo>=8 and lo-j>=Q(21,4) and hi<1024
    if hi-j<Q(16,3):
        assert j>0
        indices.append(i)
        count+=n//2
        print('counted index, spin',i,j)
    else: assert lo-j>=Q(16,3)
assert indices==[123] and p[123][1]==720
assert Q('725.25999') < Q(p[123][0])-r < Q(p[123][0])+r < Q('725.26001')
print('per sign',count)
ctx.dps=850
R=A(case['radius'])
pi=A.pi()
w=2*pi
y=A(3).sqrt()/2
pairs=[(A(u)/v,A(s)/z) for u,v,s,z in [(3,4,3,4),(1,17,16,1),(1,17,8,1),(1,18,8,1),(1,8,1,8)]]
def column(d,j,n,diff):
    t=d-A(21)/4
    weight=n*(-w*d).exp()
    x=2*w*t
    out=[]
    for a,kmax in [(0,159),(4,77)]:
        prev,L=A(0),A(1)
        dp,D=A(0),A(0)
        h=2*j*j-t*t if a else A(1)
        dh=-2*t if a else A(0)
        for k in range(1,kmax+1):
            b=2*k-1+a-x
            c=k-1+a
            if diff: dp,D=D,(b*D-c*dp-2*w*L)/k
            prev,L=L,(b*L-c*prev)/k
            if k%2:
                out.append(weight*((D-w*L)*h+dh*L if diff else L*h))
    # Divide by common sqrt(y) after differentiation
    v=n*((-1)**j)*(-w*y*t).exp()
    g=1/(2*y)-w*t
    H=g*g-1/(2*y*y)+(w*j)**2
    out.extend([v*(-w-w*y*g),v*(-2*w*g-w*y*H)] if diff else [v*g,v*H])
    def thermal(a,b):
        f=(a*b).sqrt().sqrt()
        e=-pi*(a+b)
        l=pi*(b-a)*j
        return n*f*((e*t+l).exp()+(e*t-l).exp())/2*(e if diff else 1)
    for a,b in pairs:
        out.append(thermal(a,b)-thermal(1/a,1/b))
    return out
vac=[(u+v,abs(u-v),(-1)**(u+v)) for u in [0,1] for v in [0,1]]
F=M([[sum(row)] for row in zip(*(column(A(d),j,n,False) for d,j,n in vac+p))])
J=M([column(A(d)+A(0,R.upper()),j,n,True) for d,j,n in p]).transpose()
I=M(N,N,[int(i==j) for i in range(N) for j in range(N)])
B=J.mid().solve(I,algorithm='approx').mid()
# B need not be an accurate inverse. Verify its effect with enclosing operations.
def norm(m,bound):
    rows=[sum(abs(x) for x in row).upper() for row in m.tolist()]
    assert len(rows)==N and all(u.is_finite() and u<A(bound) for u in rows)
    return max(rows)
eta=norm(B*F,'4e-478')
q=norm(I-B*J,'2e-274')
print('eta',eta.str(10),'q',q.str(10))
assert eta/R+q<1
# x -> x - B F(x) is contractive into the box. q<1 implies B is nonsingular.
print('PASS')
from math import comb
# Independent polynomial evaluation by binomial formula at center.
for d,j,n in vac+p:
    d=A(d)
    t=d-A(21)/4
    x=4*pi*t
    z=[A(1)]
    for l in range(1,160):
        z.append(-x*z[-1]/l)
    c=column(d,j,n,False)
    deriv=column(d,j,n,True)
    weight=n*(-w*d).exp()
    i=0
    for a,kmax in [(0,159),(4,77)]:
        h=2*j*j-t*t if a else A(1)
        dh=-2*t if a else A(0)
        for k in range(1,kmax+1,2):
            L=sum(comb(k+a,k-l)*z[l] for l in range(k+1))
            D=-4*pi*sum(comb(k+a,k-1-l)*z[l] for l in range(k))
            assert c[i].overlaps(weight*L*h)
            assert deriv[i].overlaps(weight*(L*dh+(D-w*L)*h))
            i+=1
    assert i==119
print('Independent binomial overlap checks passed')
