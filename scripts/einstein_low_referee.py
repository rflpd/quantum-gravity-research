"""Independent c=64 Fourier enclosures. Run with python-flint 0.9.0."""
if not __debug__: raise RuntimeError("Enable assertions")
from flint import arb as R, acb as C, ctx
ctx.prec = 112
k = 2*R.pi()
a = R(21)/4
g = 8-a
one = R(1)
def V(y, x=0):
    q = (-k*y).exp()
    return (k*a*y).exp()*(1-2*q*(k*x).cos()+q*q)
D = V(one)*(one/2+k*a+2*k/(k.exp()-1))/(k*g-one/2)
def diag(B):
    assert B > 1
    return B*(V(B)+D*(-k*g*(B-1)).exp()) - V(1/B)
def box_centers(b, N=8192):
    # Cover [0,1/2] by closed intervals. Integrate the even vacuum
    # against cos, using a real formula independent of acb quadrature.
    out = [R(0) for j in range(3)]
    for i in range(N):
        x = R(2*i+1, 1)/(4*N)
        t = x*x+b*b
        u = b/t
        q = (-k*u).exp()
        vac = (k*a*u).exp()*((1-q)**2+4*q*(k*x/(2*t)).sin()**2)
        for j in range(3):
            out[j] += (vac/t.sqrt()-V(b,x))*(k*j*x).cos()/N
    return out

def bounds(b):
    B = b+1/(4*b)
    # At |x| <= h the dual height is at least 1. Everywhere 1/r <= 1/b.
    h = (b*(1-b)).sqrt()
    err = (2*h*D+(1-2*h)*diag(B))/b
    print('b, P(1/B) cap, error cap',b,diag(B),err)
    boxes = box_centers(b)
    vals, check = [], []
    for j in range(3):
        def integrand(x, analytic):
            t = b*b+x*x
            return 2*(k*j*x).cos()*V(b/t,-x/t)/t.sqrt(analytic=analytic)
        w = C.integral(integrand,0,one/2)
        assert w.is_finite() and w.imag.contains(0)
        q = (-k*b).exp()
        direct = (k*a*b).exp()*[1+q*q,-q,0][j]
        m = w.real-direct
        assert boxes[j].overlaps(m)
        check.append((boxes[j]-err,boxes[j]+err))
        vals.append((m-err,m+err))
        print(j, 'center',m,'bounds',*vals[-1])
    return vals, check
b,c = R(4)/5,R(3)/4
for method,(L,U) in enumerate(zip(bounds(b), bounds(c))):
    for j,v in enumerate([22,18,11]):
        lo,hi = L[j]
        n = (lo-(-k*(b-c)*(15-a)).exp()*U[j][1])*(k*b*g).exp()
        print(['acb','boxes'][method],j,'P bounds',lo,hi,'count lower',n)
        assert lo>v*10**16 and hi<(v+2)*10**16
        assert n>10**22
        if method==0:
            assert lo > [22288,18898,11591][j]*10**13
            assert hi < [22858,19468,12161][j]*10**13
            assert n > [637,497,220][j]*10**20
