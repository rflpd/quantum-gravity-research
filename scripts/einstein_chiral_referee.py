"""Run with python -I scripts/einstein_chiral_referee.py. Standard library only, no input files."""
from decimal import Decimal as D, getcontext, FloatOperation, ROUND_HALF_EVEN
from fractions import Fraction as Q
from time import process_time

start = process_time()
ctx = getcontext()
ctx.prec = 160
ctx.rounding = ROUND_HALF_EVEN
ctx.traps[FloatOperation] = True

# Decimal basic operations, sqrt and exp round correctly in this context.
# Expand one representable number each way, even on exact operations.
class I:
    def __init__(self, a, b=None):
        self.a, self.b = D(a), D(a if b is None else b)
        assert self.a.is_finite() and self.b.is_finite() and self.a <= self.b
    def __add__(self, y):
        y = interval(y)
        return widen(self.a+y.a, self.b+y.b)
    __radd__ = __add__
    def __neg__(self):
        return I(self.b.copy_negate(), self.a.copy_negate())
    def __sub__(self, y):
        return self + (-interval(y))
    def __rsub__(self, x):
        return interval(x) + (-self)
    def __mul__(self, y):
        y = interval(y)
        vals = [u*v for u in (self.a,self.b) for v in (y.a,y.b)]
        return widen(min(vals),max(vals))
    __rmul__ = __mul__
    def __truediv__(self, y):
        y = interval(y)
        assert y.a > 0
        return self * widen(D(1)/y.b, D(1)/y.a)
    def __rtruediv__(self, x):
        return interval(x) / self
    def sqrt(self):
        assert self.a > 0
        return widen(self.a.sqrt(), self.b.sqrt())
    def exp(self):
        return widen(self.a.exp(), self.b.exp())
    def overlaps(self, y):
        return max(self.a,y.a) <= min(self.b,y.b)

def interval(x):
    return x if isinstance(x,I) else I(x)

def widen(a,b):
    return I(a.next_minus(), b.next_plus())

def rational(x):
    return I(x.numerator)/x.denominator

# Machin identity pi = 16 atan(1/5) - 4 atan(1/239).
# Adjacent partial sums of the alternating series straddle each arctangent.
def atan_inv(n, terms):
    s = sum(Q((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(terms))
    t = s+Q((-1)**terms,(2*terms+1)*n**(2*terms+1))
    return I(rational(min(s,t)).a, rational(max(s,t)).b)

pi = 16*atan_inv(5,125)-4*atan_inv(239,40)
assert D('3.14159') < pi.a <= pi.b < D('3.14160')
shift = Q(64-1,24)
assert 2*shift == Q(21,4)
A = rational(2*shift)
gap = rational(Q(11,4))

def weight(x,y,t,j):
    return (-pi*((x+y)*t+(x-y)*j)).exp()

def vacuum(x,y):
    # Unit vacuum, signed null subtractions from the two level-one factors.
    v = sum((-1)**(i+j)*weight(x,y,i+j-A,i-j)
            for i in (0,1) for j in (0,1))
    # Independent factorization in chiral weights.
    def chiral(z):
        return (2*pi*z*rational(shift)).exp()*(1-(-2*pi*z).exp())
    assert v.a > 0 and v.overlaps(chiral(x)*chiral(y))
    return v

def check(ell,r,K,T,sign):
    # x multiplies h and y multiplies hbar. sign*J >= K.
    x,y = (ell,r) if sign == 1 else (r,ell)
    s = 1/r
    assert ell.b < 1 < r.a and s.b < r.a
    assert (1/ell-s).a > 0 and (sign*(y-x)).a > 0
    assert T >= K >= 3
    d = (-2*pi*(r-s)*gap).exp()
    assert d.a > 0 and (1-r*d).a > 0
    # P(s,s)=r[V(r,r)+P(r,r)]-V(s,s), P(r,r)<=d P(s,s).
    B = (r*vacuum(r,r)-vacuum(s,s))/(1-r*d)
    assert B.a > 0
    # P(1/x,1/y)<=P(s,s) by t+J,t-J>=0.
    dual = vacuum(1/x,1/y)
    U = (dual+B)/(x*y).sqrt()-vacuum(x,y)
    w = weight(x,y,T,sign*K)
    assert w.overlaps((-pi*(ell*(T+K)+r*(T-K))).exp())
    assert U.a > 0 and w.a > 0
    bound = U/w
    assert int(bound.a)==int(bound.b)
    print('sign',sign,'K',K,'T',T)
    for name,z in [('r*d',r*d),('B',B),('Vdual',dual),('U',U),('w',w)]:
        print(' ',name,'~',format(z.a,'.12E'))
    print('  lower',bound.a)
    print('  upper',bound.b)
    print('  floor',int(bound.b))
    return bound

for L,R,K,T in [(Q(7,20),Q(17,10),20,22),(Q(7,40),Q(9,4),84,86)]:
    p,m = [check(rational(L),rational(R),K,T,sigma) for sigma in (1,-1)]
    assert p.overlaps(m) and int(p.b)==int(m.b)
print('CPU seconds',process_time()-start)
