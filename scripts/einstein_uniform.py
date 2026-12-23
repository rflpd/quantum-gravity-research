"""Uniform interval proof on D>=19, including the unbounded angular tail."""
from flint import arb as R,acb as C,ctx
from einstein_tail import mass


def core(r,panels=2048,blocks=4):
    pi = R.pi()
    c = pi*21/4
    dw = R(2)/panels
    ds = 1/(R(19).sqrt()*blocks)
    lo,hi = [],[]
    for k in range(blocks):
        s = (2*k+1)*ds/2 + R(0,(ds/2).upper())
        s3 = s*s*s
        value = R(0)
        for i in range(panels):
            w = (2*i+1)*dw/2 + R(0,(dw/2).upper())
            z,y = C(1,-s*w),C(r,s3*w)
            f = (-c*w*w/z+c/y).exp()*(1-(-2*pi/y).exp())
            value += (f/(z.sqrt()*y.sqrt())).real
        value *= 2*dw
        if not value.is_finite():
            raise ArithmeticError('interval failure')
        lo.append(value.lower())
        hi.append(value.upper())
    return min(lo),max(hi)


def errors(r):
    # |z|>=1, |y|>=r after scaling. Core omits the left null exponential.
    pi = R.pi()
    c = pi*21/4
    D = R(19)
    amp = 4*(c/r).exp()/r.sqrt()
    null = 2*amp*(-2*pi*D/(1+4/D)).exp()
    # |w| between 2 and sqrt(D), then sqrt(D) through D^(3/2)/2.
    arc = amp*((-2*c).exp()/c + D*D.sqrt()*(-c*D/2).exp())
    H = r+1/(4*r)
    g = R(253)/1000
    if not (D/4+1/D<g*D and H>=1 and D*(1-g)*c>2 and D*c>3):
        raise ArithmeticError('endpoint domination')
    dual = D**2*(g*H/r).sqrt()*((c*(H-(1-g)*D)).exp()+mass(R(1)/2)*(-c*D).exp())
    return null,arc,dual


def certify(panels=2048,blocks=4,verbose=True):
    ctx.dps = 50
    r,m = R(27)/2,R(10)
    data = []
    for y in (r,m):
        lo,hi = core(y,panels,blocks)
        eps = errors(y)
        if verbose:
            print('core and errors',[x.str(12) for x in (lo,hi,*eps)])
        data.append((lo-sum(eps),hi+sum(eps)))
    low,high = data[0][0],data[1][1]
    strip = low-(-2*R.pi()*(r-m)/24).exp()*high
    if verbose:
        print('lower,upper,strip',[x.str(12) for x in (low,high,strip)])
    if not (high>0 and strip>0):
        raise ArithmeticError('inconclusive')
    return strip


if __name__=='__main__':
    certify()
