"""E90. Gaussian scalar sum rule checked on a nonzero lattice difference."""
from flint import arb as R,ctx


def kernel(t):
    """Sum of z²(3−z) exp(−z)/d over positive d, z=2πd√(2t)."""
    z=2*R.pi()*(2*t).sqrt()
    q=(-z).exp()
    return z*z*q*(3*(1-q)-z*(1+q))/(1-q)**3


def lattice(radius,n):
    # The two axes have multiplicity two each. The origin cancels.
    slopes=[2*R.pi()/radius,2*R.pi()*radius]
    val=R(0)
    err=R(0)
    for b in slopes:
        val+=2*sum(kernel((b*k/(2*R.pi()))**2/2) for k in range(1,n+1))
        z=b*(n+1)
        ratio=(-b).exp()*(R(n+2)/(n+1))**3
        if not (z>3 and (-z).exp()<R(1)/2 and ratio<1):
            raise ArithmeticError('lattice tail')
        # (1+q)/(1-q)^3 <= 12 for q<=1/2. Bound the absolute tail.
        err+=24*z**3*(-z).exp()/(1-ratio)
    return val+R(0,err.upper())


def control():
    # Self-dual and double radii give distinct spectra with common vacuum.
    delta=lattice(R(2),60)-lattice(R(1),60)
    print('circle difference',delta.str(10))
    if not delta.contains(0) or not abs(delta)<R('1e-70'):
        raise ArithmeticError('circle control')
    unit=kernel(R(11)/4)
    print('uncompensated change',unit.str(12))
    if not unit<0:
        raise ArithmeticError('sign')
    return delta,unit


def finite():
    from einstein_rank import thermal,selfdual
    pi=R.pi()
    p=2*pi
    g=R(11)/4
    y0=R(1)/25
    b=y0/2
    cutoff=15000
    # |sum P(x) exp(-x)| <= 200 sqrt(y), x=pi d²/y
    e=R(1).exp()
    factor=(24*(2/e)+36*(4/e)**2+8*(6/e)**3)/R(2).sqrt()
    if not factor<200:
        raise ArithmeticError('Gaussian sum')
    mass=2*thermal(R('0.86'),selfdual())
    if not mass<10**18:
        raise ArithmeticError('fundamental domain')
    x=pi/y0
    small=136/pi*(-x).exp()*(x**3+3*x**2+6*x+6)
    large=400*thermal(b,selfdual())*(-p*(y0-b)*cutoff).exp()/(p*cutoff*y0)
    bound=small*mass+large
    a=pi/4
    rest=200*(-p*g*a).exp()/(p*g*a)
    margin=-kernel(g)-small-rest*2
    first=margin*(-p*(3-g)*a).exp()
    print('mass, lower omitted, upper omitted, contrast, first',
          *(z.str(9) for z in (mass,small*mass,large,bound,first)))
    if not (bound<R('1e-8') and first>R('2e-4')):
        raise ArithmeticError('comparison')
    return bound,first


if __name__=='__main__':
    ctx.dps=120
    control()
    finite()
