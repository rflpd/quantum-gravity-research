"""Interval Fourier projection at |J|=948 under the full E4 assumptions."""
from flint import arb as R,acb as C,ctx
from einstein_tail import mass,vacuum


def projection(r,panels=16384):
    # Divide both sides by exp(pi*a/d) where d=1/19.
    d = R(1)/19
    pi = R.pi()
    a = R(21)/4
    scale = (-pi*a/d).exp()
    # Reciprocal temperatures have real parts >=1/L,1/H.
    L,H = d+1/(4*d),r+1/(4*r)
    if not (H>=L and L>=1):
        raise ValueError('wrong ordering')
    err = scale*(vacuum(L,H)+mass(R(1)/2))*(L*H/(d*r)).sqrt()
    # Bound the entire outer arc by its supremum times length.
    edge = R(1)/64
    outer = 4*(pi*a*(d/(d*d+edge*edge)+1/r-1/d)).exp()/(d*r).sqrt()
    # Integrate the real part by enclosing every value on each interval.
    dx = edge/panels
    half = R(0,(dx/2).upper())
    total = R(0)
    for i in range(panels):
        x = (2*i+1)*dx/2+half
        z,w = C(d,-x),C(r,x)
        h,k = 1/z,1/w
        y = (pi*a*(h+k-1/d)-C(0,2*pi*948*x)).exp()
        y *= (1-(-2*pi*h).exp())*(1-(-2*pi*k).exp())
        total += (y/(z.sqrt()*w.sqrt())).real
    inner = 2*dx*total
    if not (inner.is_finite() and err.is_finite() and outer.is_finite()):
        raise ArithmeticError('interval failure')
    return inner,err,outer


def bound():
    ctx.dps = 50
    r,m = R(27)/2,R(10)
    x,y,z = projection(r)
    u,v,w = projection(m)
    low = x.lower()-y-z
    high = u.upper()+v+w
    for args in ((x,y,z,low),(u,v,w,high)):
        print([f.str(14) for f in args])
    strip = low-(-2*R.pi()*(r-m)/24).exp()*high
    # Each copy contributes at most exp(-2*pi*d*948), in unscaled units.
    number = strip*(R.pi()*(R(21)/4*19+R(2)*948/19)).exp()
    print('strip',strip.str(15),'count',number.str(15))
    if not (low>0 and high>0 and strip>0):
        raise ArithmeticError('no positive count')
    return number


if __name__=='__main__':
    bound()
