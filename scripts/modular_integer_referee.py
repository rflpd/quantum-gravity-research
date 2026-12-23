"""Replay with python-flint and the supplied case.json as argv[1]."""
import json, sys, time
from fractions import Fraction
from flint import arb as A, arb_mat as M, fmpq, ctx

start=time.monotonic()
ctx.prec=2304
def require(ok):
    if not ok: raise ValueError("verification failed")

def decimal(s):
    require(type(s) is str)
    f=Fraction(s)
    return A(fmpq(f.numerator,f.denominator))

with open(sys.argv[1]) as file:
    data=json.load(file)
r=decimal(data["radius"])
require(Fraction(data["radius"])==Fraction(1,10**330))
P=[(decimal(d),j,n) for d,j,n in data["points"]]
N=len(P)
require(N==80+39+3)
offset=A(0,r.abs_upper())
for d,j,n in P:
    require(type(j) is int and type(n) is int and n>0)
    require(d+offset>=8 and d+offset>abs(j))
print(N,"points, lower bounds on gap and Delta-|J|",
      min((d+offset).lower() for d,j,n in P).str(12),
      min((d+offset-abs(j)).lower() for d,j,n in P).str(12))

a=2*A.pi()
c=A(21)/4
b=A(3)/4
y=A(3).sqrt()/2

def rows(d,j,n):
    # pairs of value and derivative wrt this dimension, multiplicity held fixed
    t=d-c
    x=2*a*t
    w=n*(-a*d).exp()
    for alpha,kmax,p,dp in [(0,159,A(1),A(0)),(4,77,2*j*j-t*t,-2*t)]:
        u,v=A(0),A(1)
        du,dv=A(0),A(0)
        for k in range(1,kmax+1):
            h=2*k-1+alpha-x
            g=k-1+alpha
            u,v,du,dv=v,(h*v-g*u)/k,dv,(h*dv-2*a*v-g*du)/k
            if k%2:
                yield w*p*v,w*(p*dv+(dp-a*p)*v)
    # invariant, common constant exp(-a*c) removed from all terms
    def term(z):
        return n*z.sqrt()*(-a*(z*t+c)).exp()
    left,right=term(b),term(1/b)
    yield left-right,a*(right/b-b*left)
    s=(-1)**(j%2)*term(y)
    l=1/(2*y)-a*t
    hess=l*l-1/(2*y*y)+(a*j)**2
    yield s*l,-a*s*(1+y*l)
    yield s*hess,-a*s*(2*l+y*hess)

# vacuum q^0 qbar^0 times (1-q)(1-qbar)
V=[(A(i+k),i-k,(-1)**(i+k)) for i in (0,1) for k in (0,1)]
centers=[list(rows(*p)) for p in P+V]
f=M([[sum(v for v,_ in row)] for row in zip(*centers)])
jac=M([[dv for _,dv in col] for col in centers[:N]]).transpose()
box=M([[dv for _,dv in rows(d+offset,j,n)] for d,j,n in P]).transpose()
I=M(N,N)
for i in range(N): I[i,i]=1
C=jac.mid().inv().mid()
move=C*f
defect=I-C*box
def norm(B):
    return max(sum(x.abs_upper() for x in row).upper() for row in B.tolist())
eta=norm(move)
q=norm(defect)
print("upper bounds: shift",eta.str(12),"Lipschitz",q.str(12))
require(q<1 and eta+q*r<r)
print("PASS: strict self-map and contraction; root distance <=", (eta/(1-q)).upper().str(12))
print("seconds",time.monotonic()-start)

# Optional independent checks of the same rows, including the vacuum product.
if '--audit' in sys.argv:
    from math import factorial, comb
    from flint import arb_series as S
    ctx.cap=2
    def coeffs(k,h):
        return [(-1)**i*comb(k+h,k-i)*factorial(k)//factorial(i)
                for i in range(k+1)]
    polynomials=[(k,h,coeffs(k,h)) for h,last in [(0,159),(4,77)]
                 for k in range(1,last+1,2)]
    for (d,j,n),col in zip(P+V,centers):
        D=S([d,1])
        T=D-21*A(1)/4
        W=(-2*A.pi()*D).exp()*n
        X=4*A.pi()*T
        for (k,h,co),(val,der) in zip(polynomials,col):
            p=S([co[-1]])
            for z in reversed(co[:-1]):
                p=p*X+z
            p=p*W/factorial(k)
            if h: p=p*(2*j*j-T*T)
            require(val.overlaps(p[0]) and der.overlaps(p[1]))
        def basic(z):
            return W*z.sqrt()*((1-z)*a*T).exp()
        u=basic(A(3)/4)-basic(A(4)/3)
        # Taylor coefficients of sqrt(y+e) and exp(-a*t*e)
        F=basic(y)*(1 if j%2==0 else -1)
        B=-a*T
        grad=F*(B+1/(2*y))
        diff=2*F*(B*B/2+B/(2*y)-1/(8*y*y)+(a*j)**2/2)
        for p,(val,der) in zip((u,grad,diff),col[-3:]):
            require(val.overlaps(p[0]) and der.overlaps(p[1]))
    ctx.cap=3
    def vac(z,x):
        rho=(-a*z).exp()
        return z.sqrt()*(a*c*(z-1)).exp()*(1-2*rho*(a*x).cos()+rho*rho)
    yy=vac(S([y,1]),S([-A(1)/2]))
    xx=vac(S([y]),S([-A(1)/2,1]))
    thermal=vac(S([b]),S([0]))-vac(S([1/b]),S([0]))
    for i,val in enumerate([thermal[0],yy[1],2*(yy[2]-xx[2])],119):
        require(val.overlaps(sum(col[i][0] for col in centers[N:])))
    print("audit PASS, total seconds",time.monotonic()-start)
