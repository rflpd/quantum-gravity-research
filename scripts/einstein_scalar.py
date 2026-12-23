"""Integrated scalar continuum of the unmodified MWK vacuum completion."""
from math import factorial
from flint import arb as R,ctx


def mass(end,terms=120):
    """Integral of rho_0(E) dE/E on (0,end]. No threshold atom."""
    a = R(21)/4
    if not 0<end<=3 or terms<1:
        raise ValueError('range')
    h,l = 2*R.pi()*a.sqrt(),2*R.pi()*(a-2).sqrt()
    big,small = (2*h)**2*end,(2*l)**2*end
    plus,minus = (h+l)**2*end,(h-l)**2*end
    total = R(0)
    for n in range(1,terms+1):
        den = R(2*n+1).zeta()
        num = R(2*n).zeta()*(big**n+small**n)-2*(plus**n+minus**n)
        term = num/(den*n*factorial(2*n))
        if not term>0:
            raise ArithmeticError('unresolved coefficient')
        total += term
    # |S| <= m, four cosh products and the factor 2. zeta(2n)<2.
    n = terms+1
    ratio = big/((2*n+2)*(2*n+1))
    if not ratio<1:
        raise ArithmeticError('tail')
    tail = 16*big**n/(n*factorial(2*n)*(1-ratio))
    return total+R(0,tail.upper()),tail


if __name__=='__main__':
    ctx.dps = 100
    for b in (R(11)/4,R(3)):
        v,err = mass(b)
        print(b.str(5),v.str(32),err.str(6))
