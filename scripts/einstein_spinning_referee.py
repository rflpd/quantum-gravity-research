"""Run from the project root with python-flint. Only the two designated inputs are read."""
import json,time,sys
from math import comb
if not __debug__: raise RuntimeError("Assertions required")

from flint import arb as R, arb_mat as M, arb_poly as P, ctx
start=time.process_time()
def log(*a):print(round(time.process_time()-start,3),*a,flush=True)
ctx.prec=int(sys.argv[1]) if len(sys.argv)>1 else 3072
with open('data/derived/modular-bootstrap/high-p100.json') as f:
 high,=[s['high'] for s in json.load(f)['selected'] if s['high']['P']==100]
nodes=list(map(R,high['levels_t'][4:]))
with open('data/derived/einstein/spinning.json') as f:
 data=json.load(f)
 assert data['released']==3
 c=list(map(R,data['coefficients']))
assert len(c)==24 and len(nodes)==46 and all(x<y for x,y in zip(nodes,nodes[1:]))
c=iter(c)
T=P([0,1]); D=P.from_roots(nodes)**2
pi=R.pi()
def check_modes(m):
 # Scaled Cartesian coordinates sqrt(pi)*p. z is their squared norm.
 # Angular polynomial times (2*pi)^m equals (-1)^(m/2) Re (X+iY)^(2m).
 # Compare after setting X^2=1 and Y^2=w (homogeneity).
 w=P([0,1])
 u,h=1+w,1-w
 ang={0:P([1]),2:u**2-2*h**2,4:u**4-8*u**2*h**2+8*h**4}[m]
 assert all(ang[i]==(-1)**(m//2+i)*comb(2*m,2*i) for i in range(m+1))
 # Store j! times coefficient of z^j in L_n^(2m)(2z).
 # Fourier on Gaussian times polynomial applies exp(Laplacian/4)
 # then evaluates at -i times the arguments. The one-step Laplacian/4
 # on z^r times this harmonic lowers r with factor r*(r+2m).
 for n in range(1,202-m,2):
    e=[(-2)**r*comb(n+2*m,n-r) for r in range(n+1)]
    for j in range(n+1):
        y=sum(e[r]*comb(r+2*m,r-j) for r in range(j,n+1))
        assert (-1)**(j+m)*y==-e[j]
 log("Fourier odd",m,(202-m)//2)
def radial(m):
 check_modes(m)
 count=9-m//2
 a,b=P([]),P([1])
 L=[]
 for n in range(2*(92+count)):
    if n%2:L.append(b)
    a,b=b,((2*n+2*m+1-T*(4*pi))*b-a*(n+2*m))*(R(1)/(n+1))
 # A certified nonsingular leading block removes the 92 Hermite constraints.
 rows=[[p(t) for p in L] for t in nodes]+[[p.derivative()(t) for p in L] for t in nodes]
 W=M([r[:92] for r in rows]).solve(M([r[92:] for r in rows]),algorithm='precond')
 log('solve',m,min(u.rel_accuracy_bits() for u in W.entries()))
 basis=[]; F=P([])
 for k in range(count):
    q=L[92+k]-sum((L[j]*W[j,k] for j in range(92)),P([]))
    for x,p in basis:q=q-p*(x**m*q(x))
    x=R(2+k) if k else R(11)/4
    # Each nonzero pivot gives existence and uniqueness for this k.
    assert not q(x).contains(0)
    p=q*(1/(q(x)*x**m))
    basis.append((x,p))
    F=F+p*next(c)
 # Exact divisibility follows from the enforced constraints and distinct nodes.
 Q,rem=divmod(F,D)
 assert all(u.contains(0) for u in rem.coeffs())
 log('quot',m,Q.degree(),min(u.rel_accuracy_bits() for u in Q.coeffs()))
 return F,Q
(A,B,C),(a,b,d)=zip(*(radial(m) for m in [0,2,4]))
assert list(c)==[]
def value(t,j):
 return A(t)+(t*t-2*j*j)*B(t)+(t**4-8*t*t*j*j+8*j**4)*C(t)
v=-R(21)/4
vac=sum((-1)**(i+j)*(-2*pi*(i+j)).exp()*value(v+i+j,i-j) for i in (0,1) for j in (0,1))
log('vac stripped',vac.str(25))
for i in range(3):
 log("vac level",i,value(v+i,i%2).str(20))
for j in range(3):
 t=max(R(11)/4,R(j))
 log(j,value(t,j).str(16),value(max(t,R(3)),j).str(16))
U=a+T**2*b+T**4*d
V=-2*b-8*T**2*d
W=8*d
assert vac>0
def positive(a,b,c):
 # a + bu + cu^2, 0<=u<=1
 return a>0 and a+b+c>0 and (2*a+b>0 or c<0 or b+2*c<0 or 4*a*c>b*b)
# u=J^2/t^2. Prove every coefficient in powers of t-10 positive on [0,1].
N=10
Ps=[p(T+N) for p in [U,T**2*V,T**4*W]]
assert max(p.degree() for p in Ps)==109
assert all(positive(*(p[i] for p in Ps)) for i in range(110))
log("tail",N,"all 110 positive")
def certify(F,l,r,depth=0):
 H=F(T+l)
 if H[0]<0:
    log('violation',j,l.str(16),value(l,j).str(24))
    raise ValueError()
 assert depth<55
 # For x=t-l in [0,r-l] a Horner lower bound updates to
 # coeff + min(0,previous_bound)*(r-l). Track its lower endpoint.
 lower=R(0)
 for z in reversed(H.coeffs()):
    lower=z+(0 if lower>0 else lower*(r-l))
 if lower>0:return 1,depth
 mid=(l+r)/2
 i,h=certify(F,l,mid,depth+1)
 k,g=certify(F,mid,r,depth+1)
 return i+k,max(h,g)
pieces=0
for j in range(N):
 lo=max(R(3),R(j)) if j else R(11)/4
 count,depth=certify(U+j*j*V+j**4*W,lo,R(N))
 pieces+=count
 log('bounded',j,count,depth)
log('certified',pieces)
