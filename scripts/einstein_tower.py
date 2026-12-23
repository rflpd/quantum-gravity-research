"""E19. Two integer high-spin towers that fool the leading moment bounds."""
from fractions import Fraction
from math import isqrt
from flint import arb as R,ctx
from einstein_inverse import require


def level(j,b,m):
    """Return exact squared coordinate v, and exact integer count if resolved."""
    if (type(j)!=int or j<67200 or type(b)!=int or b not in (2,3)
            or type(m)!=int or m<1):
        raise ValueError('level')
    v = Fraction(21*m*m,8*j*b*b)
    # The definition is the mathematical ceiling, even if Arb cannot decide it.
    for prec in (2500,5000,10000):
        with ctx.workdps(prec):
            x = R(v.numerator)/v.denominator
            a,p = R(21)/4,2*R.pi()
            def k(y):
                return (2/y).sqrt()*((p*(2*a*y).sqrt()).cosh()-
                                      (p*((2*a-4)*y).sqrt()).cosh())
            z = (2*x/m*k(j+x)*k(x)).ceil().unique_fmpz()
            if z is not None and z>0:
                return v,int(z)
    raise ArithmeticError('ceiling unresolved')


def window(b):
    if b not in (2,3):
        raise ValueError('tower')
    n = isqrt(26000*4*b*b//21)
    require(21*n*n<26000*4*b*b<21*(n+1)**2 and 21*12>4*b*b,'endpoints')
    return n,Fraction(n*(n+1)*(2*n+1),6*b**3)


def bounds():
    ctx.dps = 80
    D,p,a = R(160),2*R.pi(),R(21)/4
    c = p*a/2
    # All ratios hereafter are for D e^(-2 c D) times the physical sum.
    require(a/2-4/D**2>1 and 8-1/D>7,'strip')
    const = 32*(R.pi()/(7*p)).sqrt()*(2*a*p/(4*7)).exp()
    require(const<128 and (-2*p*D).exp()<R(1)/2,'Gaussian integral')
    # Half-line quadrature plus ceiling error. Compare at D=160
    # after dividing by the allowed error. Each ratio decreases.
    wide = 256*(p*(1/D+R('.55')*D-2*D)+3*D).exp()/(3*D**2)
    rounding = ((3-2*c)*D).exp()
    require(2*p-R('.55')*p>3 and 2*c>3 and wide+rounding<1,'uniform moments')
    # At B=8 use width two. Ratio to exp(-cD), the second-cusp scale.
    fixed = 256*(32*p+(c-4*p)*D).exp()+3*D**2*(-c*D).exp()
    require(c<4*p and c*D>2 and fixed<R('1e-100'),'second cusp error')
    return dict(strip=const,moment_fraction=wide+rounding,second_fraction=fixed)


if __name__=='__main__':
    print({k:x.str(9) for k,x in bounds().items()})
    for b in (2,3):
        print('grid',b,'window',window(b),'first v and count digits',
              [(v,len(str(n))) for v,n in [level(67200,b,1)]])
