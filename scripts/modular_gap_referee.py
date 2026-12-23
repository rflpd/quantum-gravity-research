"""Independent fixed-support check. Only input/output adapted after review."""
from pathlib import Path
if not __debug__:
    raise RuntimeError('Requires assertions enabled')
from flint import arb as R, arb_mat as M, ctx
import json,time,math
start=time.monotonic()
ctx.prec=1536
ctx.threads=1
packet=json.loads((Path(__file__).resolve().parents[1]/'data/derived/gap-consistency/full-80.json').read_text())
D=packet['den']
S=packet['support']
n=len(S)
assert type(D)==int and D>0 and n==122==len(set(map(tuple,S)))
assert all(type(d)==type(j)==int and d>=8*D and abs(j)<d and j%D==0 for d,j in S)
print('den, min/max d, min d-|j|, max |j|',D,min(d for d,j in S),max(d for d,j in S),min(d-abs(j) for d,j in S),max(abs(j) for d,j in S))
p=2*R.pi()
a=R(21)/4
b=R(3)/4
h=R(3).sqrt()/2
def odd(x,k,alpha):
    prev,current=R(1),1+alpha-x
    out=[current]
    for m in range(2,k+1):
        prev,current=current,((2*m-1+alpha-x)*current-(m-1+alpha)*prev)/m
        if m%2: out.append(current)
    return out
def rows(delta,J):
    t=delta-a
    u=p*t
    def H(y): return y.sqrt()*((1-y)*u).exp()
    phi=H(h)*((-1) if J%2 else 1)
    v=1/(2*h)-u
    return odd(2*u,159,0)+[(2*J**2-t*t)*z for z in odd(2*u,77,4)]+[
        H(b)-H(1/b),phi*v,phi*(v*v-1/(2*h*h)+(p*J)**2)]
A=M([rows(R(d)/D,j//D) for d,j in S]).transpose()
V=M(n,1)
for l in (0,1):
    for r in (0,1):
        V+=M(n,1,rows(R(l+r),l-r))*((-1)**(l+r)*(-p*(l+r)).exp())
I=M(n,n)
for i in range(n): I[i,i]=1
# Approximate inverse is a candidate only. Certify every bound on exact dyadic midpoints.
B=A.mid().solve(I,algorithm='approx').mid()
w=(-(B*V)).mid()
def norm(X):
    return max(sum(z.abs_upper() for z in row).upper() for row in X.tolist())
q=norm(I-B*A)
e=norm(B*(A*w+V))
print('q,e',q.str(10),e.str(10))
assert q<1
err=(e/(1-q)).upper()
W=[z+R(0,err) for z in w.entries()]
lo=min(range(n),key=lambda i:w[i,0])
hi=max(range(n),key=lambda i:w[i,0])
print('error',err.str(10),'positive',sum(z>0 for z in W))
for i in (lo,hi):
    print(i,S[i],W[i].str(18))
assert all(z>0 for z in W)
assert all(W[lo]<W[i] for i in range(n) if i!=lo)
assert all(W[hi]>W[i] for i in range(n) if i!=hi)
print('vac',*[V[i,0].str(14) for i in (0,80,119,120,121)])
res=A*M(n,1,W)+V
assert all(0 in z for z in res.entries())
print('residual upper',norm(res).str(8),'time',time.monotonic()-start)
# Second construction: direct polynomial coefficients, unabsorbed trace, product nulls
def direct(delta,J):
    t=delta-a
    powers=[R(1)]
    for k in range(1,160):
        powers.append(-powers[-1]*2*p*t/k)
    def L(k,alpha):
        return sum(math.comb(k+alpha,k-i)*powers[i] for i in range(k+1))
    return [L(k,0) for k in range(1,160,2)]+[(2*J*J-t*t)*L(k,4) for k in range(1,78,2)]
def raw(delta,J,vac=False):
    z=p*(a-delta)
    def f(y):
        return y.sqrt()*(z*y).exp()
    def therm(y):
        return f(y)*((1-(-p*y).exp())**2 if vac else 1)
    F=f(h)*(-1 if J%2 else 1)
    Fy=F*(z+1/(2*h))
    Fdiff=F*(z*z+z/h-1/(4*h*h)+(p*J)**2)
    # N = 1 - 2 exp(-p y) cos(p x) + exp(-2p y)
    r=(-p*h).exp() if vac else R(0)
    N=(1+r)**2
    Ny=-2*p*(r+r*r)
    Ndiff=4*p*p*(r+r*r)
    return [therm(b)-therm(1/b),Fy*N+F*Ny,Fdiff*N+2*Fy*Ny+F*Ndiff]
def alt(delta,J):
    return direct(delta,J)+[x*(p*(delta-a)).exp() for x in raw(delta,J)]
AA=M([alt(R(d)/D,j//D) for d,j in S]).transpose()
v0,v1,v2=[direct(R(i),i%2) for i in range(3)]
r=(-p).exp()
VV=M(n,1,[x-2*r*y+r*r*z for x,y,z in zip(v0,v1,v2)]+[x*(-p*a).exp() for x in raw(R(0),0,True)])
assert AA.overlaps(A) and VV.overlaps(V)
assert norm(I-B*AA)<R('1e-239') and norm(B*(AA*w+VV))<R('1e-325')
print('second check passed',time.monotonic()-start)
for i in (0,1):
    mult=W[i]*(p*S[i][0]/D).exp()
    print('multiplicity',S[i],mult.str(34))
    assert mult.floor()==mult.ceil()-1
