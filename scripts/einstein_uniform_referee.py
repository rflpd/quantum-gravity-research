"""Independent real Arb certificate. Run with python-flint, assertions enabled."""
from flint import arb as R, ctx
if not __debug__:
    raise RuntimeError("Run without -O")
ctx.prec = 128
pi = R.pi()
a = R(21)/4
p, q = pi*a, 2*pi
d = R(19)
assert 2*948 > a*d*d
k = (-q*7/48).exp()
b = 4*p/5
# Full-line integral w^(2n) exp(-t w^2)
def moment(n, t):
    ans = (pi/t).sqrt()
    for i in range(n):
        ans *= (2*i+1)/(2*t)
    return ans
def right(r):
    return (p/r).exp()*(1-(-q/r).exp())/r.sqrt()
def derivative(r):
    return (p/r).exp()/r.sqrt()*((1/(2*r)+p/r**2)*q/r+q/r**2)
def envelope(r):
    return (p/r).exp()*q/r/r.sqrt()
H,L = R(27)/2,R(10)
C = right(H)-k*right(L)
M = derivative(H)+k*derivative(L)
U = envelope(H)+k*envelope(L)
assert C>0
# P(1/2,1/2) <= B
B = 2*(4*p).exp()/(1-2*(-q*3/2*(8-a)).exp())
assert B < (10*p).exp()
assert (1+R(1)/400).sqrt() < R('1.01')
assert 3/(2*d)<p/2
# Real inverse arguments 1/A,1/B_r after capping the left at 2.
# A=max(1/2,1/D+D*x^2), B_r=r+x^2/r. The prefactor is
# D sqrt(A B_r / |l z|) <= 1.01 D^(3/2). Both terms decrease for D>=19.
def primary(r):
    return R('1.01')*d*d.sqrt()*((p*(1/d+d/4+r+1/(4*r)-d)).exp()+B*(-p*d).exp())
# Re K integral on [-2,2]
base=moment(0,p)-(-4*p).exp()/(2*p)
loss=moment(1,p)/(4*d)+(moment(1,b)/4+p*p*moment(3,b))/(2*d)
core=C*(base-loss)
# Right derivative times integral |w| exp(-b w^2) times s^3.
variation=M/(d*d.sqrt()*b)
null=4*U*(-q*d/(1+4/d)).exp()
# Outside the core, |left null factor| <= 2.
# Split at sqrt(D), using Gaussian decay then the full interval length D^(3/2).
middle=2*U*(-2*p).exp()/p
outer=2*U*d*d.sqrt()*(-p*d/2).exp()
errH,errL=primary(H),primary(L)
lower=core-variation-null-middle-outer-errH-k*errL
for key in 'k C M U base loss core variation null middle outer errH errL lower'.split():
    print(key,globals()[key])
assert lower > R('0.0145101') > R('0.01')
