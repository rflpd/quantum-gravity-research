"""Isolated finite S referee. Run with python-flint, without -O."""
from pathlib import Path
from flint import arb as A, arb_mat as M, ctx, fmpq as Q
from time import process_time
import json, hashlib, sys
if not __debug__: raise RuntimeError("checks require assertions")
ctx.prec=576
ctx.threads=1
data=open(Path(__file__).resolve().parents[1]/'data/derived/einstein/sample-interior.json','rb').read()
print('input SHA256',hashlib.sha256(data).hexdigest())
assert hashlib.sha256(data).hexdigest()=='dae2c7e8094d2c4ad32886e1740a8d53603ca926687dc45752e792726587be0f'
a,b=json.loads(data)
assert all(type(u)==int for u,j,n in a)
assert all(type(u)==str for u,j,n in b)
extra=[(44,0,2*10**19),(44,1,10**19)]
fixed=[(A(u)/16,j,n) for u,j,n in a+extra]
move=[(A(u),j,n) for u,j,n in b]
vac=[(A(l+r)-A(21)/4,abs(l-r),(-1)**(l+r)) for l in range(2) for r in range(2)]
g=A(11)/4
tau=2*A.pi()
def check(terms):
    for t,j,n in terms:
        assert type(j)==type(n)==int and j>=0 and n>0 and (j==0 or n%2==0)
        assert t.is_finite() and t>=g and t>=j and (j!=2 or t>3), (t,j,n)
check(fixed+move)
grid=[(Q(k,16),Q(50+3*i,100)) for i in range(26) for k in range(9)]
assert (0,Q(4,5)) in grid and Q(4,5)*Q(5,4)==1
grid.remove((0,Q(5,4))) # negative of row at 4/5
d=len(grid)
assert d==len(move)==233
def side(x,y):
    w=A(y).sqrt()
    c=-tau*y
    cosines=[(A(2*j*x)).cos_pi() for j in range(37)]
    def term(t,j,n):
        return (c*t).exp()*cosines[j]*n
    v=w*sum(term(*z) for z in vac+fixed)
    return v,c,[w*term(*z) for z in move]
rows=[]
for x,y in grid:
    h=x*x+y*y
    rows.append((side(x,y),side(-x/h,y/h)))
print('sides cpu',process_time())
I=M([[int(i==j) for j in range(d)] for i in range(d)])
# Residual at the exact decimal center. Pairing the two signs of
# nonzero spin gives N cos(2 pi j x), since each sign has N/2 copies.
f=M(d,1,[v-u+sum(p)-sum(q) for (v,c,p),(u,e,q) in rows])
def derivative(box):
    jac=[]
    for (v,c,p),(u,e,q) in rows:
        # Column m depends only on that term's own shift s_m in box.
        cp=c*(c*box).exp()
        eq=e*(e*box).exp()
        jac.append([cp*t-eq*z for t,z in zip(p,q)])
    return M(jac)
def norm(mat):
    bounds=[sum(abs(x) for x in row).upper() for row in mat.tolist()]
    assert all(t.is_finite() and t.is_exact() for t in bounds)
    return max(bounds)
# Treat B as an arbitrary fixed dyadic matrix. No accuracy assumption
# on the approximate solve enters either inequality below.
B=derivative(A(0)).mid().solve(I,algorithm='approx').mid()
step=-(B*f)
r=A(2)**(-167)
box=A(0,r)
L=norm(I-B*derivative(box))
eta=norm(step)
print('radius',r.str(9),'eta upper',eta.str(9),'L upper',L.str(9))
assert L<1 and eta+L*r<r
# T(s)=s-B f(s) is contractive on the closed infinity ball and maps
# it into itself. B is nonsingular since B Df(0) is within 1 of I.
# The unique zero satisfies ||s-step|| <= L r.
assert eta+L*r<A("2.748e-51") and L*r<A("8.17e-77")
if '--shifts' in sys.argv:
    for m,u in enumerate(step.entries()):
        print(m,(u+A(0,(L*r).upper())).str(30))
enclosed=[(t+box,j,n) for t,j,n in move]
check(enclosed)
def Z(y,terms):
    return sum(n*(-tau*y*t).exp() for t,j,n in terms)
Vprime=sum(n*(A(1)/2-tau*t)*(-tau*t).exp() for t,j,n in vac)
U=Vprime/(tau*g-A(1)/2)
y=A(21)/100
W=(Z(1/y,vac)+U*(-tau*(1/y-1)*g).exp())/y-Z(y,vac)
for h,limit in [(A(1),U),(y,W)]:
    z=Z(h,fixed+enclosed)
    print('y',h.str(5),'sum',z.str(15),'bound',limit.str(15),'ratio',(z/limit).str(12))
    assert z>0 and z<limit
print('PASS cpu',process_time())
