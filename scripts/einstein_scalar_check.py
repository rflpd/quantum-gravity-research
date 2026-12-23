"""Check the unmodified scalar continuum by summing small denominators."""
from math import gcd
from flint import arb as R,acb as C,ctx


def direct(b,terms=64):
    ctx.dps = 60
    if not 0<b<=3 or terms<1:
        raise ValueError('range')
    total = R(0)
    top = 2*R.pi()*(R(21)*b/4).sqrt()
    low = 2*R.pi()*(R(13)*b/4).sqrt()
    for m in range(1,terms+1):
        units = [k for k in range(1,m+1) if gcd(k,m)==1]
        ram = sum((2*R.pi()*k/m).cos() for k in units)
        # x=sqrt(E/b). The null terms are conjugates at spin zero.
        def integrand(x,analytic):
            def part(z):
                return z*z*x*(C(0,z)*x).sinc()**2
            return 4*(len(units)*(part(top/m)+part(low/m))
                      -2*ram*(part((top+low)/(2*m))+part((top-low)/(2*m))))/m
        total += C.integral(integrand,0,1).real
    x = 2*top
    tail = 4*x*x*(x/(terms+1)).exp()/terms
    result = total+R(0,tail.upper())
    if not result.is_finite():
        raise ArithmeticError('quadrature')
    return result


if __name__=='__main__':
    for b in (R(11)/4,R(3)):
        print(direct(b).str(22))
