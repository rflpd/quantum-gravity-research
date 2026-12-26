"""Independent finite angular projection. Run python -I replay.py with python-flint."""
import time, math, flint
from flint import arb, acb, ctx
start=time.monotonic()
ctx.prec=1152
print('flint',flint.__version__,'bits',ctx.prec)
p=2*arb.pi()
a=arb(21)/4
j=2047
D=(8*arb(j)/21).sqrt()
l=1/(2*D)
r=D/4
gap=arb(11)/4
M=32768
alpha=p*(2*a).sqrt()
beta=p*(2*a-4).sqrt()
def A(y):
    return (alpha*y).cosh()-(beta*y).cosh()

Q=arb(0)
for m in range(9):
    n=32+math.isqrt(2048)+m*m
    weights=arb(0)
    for k in range(n):
        z,v=arb.legendre_p_root(n,k,weight=True)
        s=m+(1+z)/2
        w=v/2
        assert m<s<m+1 and w>0
        weights+=w
        x=(j+s*s).sqrt()
        Q+=4*w*A(x)*A(s)/x*(-p*(l*j+(l+r)*s*s)).exp()
    assert weights.contains(1) and weights.rad()<arb('1e-235')
assert Q>0
print('Q',Q.str(205),flush=True)

# W(t,t) <= exp(p*a*t). Upper bounds for P(1,1) and F(h,h).
t=arb(9)/10
den=t*(p*gap*(1-t)).exp()-1
assert den>0
B=(p*a/t).exp()/den
def diag(h):
    assert 0<h<1
    return ((p*a/h).exp()+B)/h
h=arb(7)/100
assert l/(l*l+arb(1)/4)>h and r/(r*r+arb(1)/4)>h
dual=diag(h)/(l*r).sqrt()
u=3*l/4
v=r/2
assert u<l<1<v<r
# For u<1<r, P(u,r)<=F(u,1)=(W(1/u,1)+P(1/u,1))/sqrt(u).
mixed=((p*a/2*(1/u+1)).exp()+B)/u.sqrt()
pos=mixed*(-p*(l-u)*(j+M)).exp()
neg=diag(l)*(-p*(r-v)*(M-j)).exp()
assert 1<j<M-1
for label,val in [('dual',dual),('positive aliases',pos),('negative aliases',neg)]:
    print(label,(val/Q).str(12),flush=True)

# Four signed vacuum terms in the transformed coordinates.
def term(k):
    theta=arb(k)/M
    z=acb(l,-theta)
    y=acb(r,theta)
    L=1/z
    R=1/y
    c=p*a/2
    front=(c*(L+R)).exp()
    e=(-p*L).exp()
    f=(-p*R).exp()
    vacuum=front*(1-e-f+e*f)
    phase=acb(0,-p*j*theta).exp()
    if k in (0,1,M//4,M//2):
        assert vacuum.overlaps(((c*L).exp()*(1-e))*((c*R).exp()*(1-f)))
        assert phase.overlaps(acb(-2*j*theta).exp_pi_i())
    return (phase*vacuum/z.sqrt()/y.sqrt()).real
T=(term(0)+term(M//2)+2*sum(term(k) for k in range(1,M//2)))/M
delta=(T-Q)/Q
tol=arb(10)**(-160)
lo=(T-dual-pos-neg-Q)/Q
hi=(T+dual-Q)/Q
print('T',T.str(205))
print('relative difference',delta.str(30))
print('lower',lo.str(30),'upper',hi.str(30))
print('relative difference divided by tolerance',(delta/tol).str(18))
if lo>tol or hi < -tol:
    print('disjoint')
elif lo > -tol and hi < tol:
    print('necessary enclosure inside proposal')
else:
    print('inconclusive')
assert dual/Q < arb('4.45e-93')
assert pos/Q < arb('1e-175') and neg/Q < arb('1e-280000')
assert arb('-8.396168407e-83') < lo and hi < arb('-8.396168405e-83')
assert hi < -tol
print('elapsed' ,time.monotonic()-start)
