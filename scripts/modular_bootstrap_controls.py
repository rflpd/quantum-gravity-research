"""Adversarial controls for positivity and exact product-basis test."""
from fractions import Fraction as F
from math import comb, factorial
from flint import arb_poly, ctx
from modular_bootstrap_certificate import cover_halfline


def coeff(n,j):
    # coefficient of x^j in L_n^(-1/2)(x)
    if not 0<=j<=n:
        return F(0)
    val=F((-1)**j,factorial(j))
    for k in range(n-j):
        val*=F(2*n-1-2*k,2*(k+1))
    return val


def binom(n,j):
    return comb(n,j) if 0<=j<=n else 0


def harmonic(n,j):
    return binom(n,j-2)-6*binom(n,j-1)+binom(n,j)


def verify(m):
    # Expand (X^2-6XY+Y^2)L_m^4(X+Y) directly, compare to the
    # product basis of total index m+2 via the leading monomials.
    n=m+2
    c=[[coeff(i,j) for j in range(n+1)] for i in range(n+1)]
    a=[F(harmonic(m,i)*factorial(i)*factorial(n-i),factorial(m)) for i in range(n+1)]
    for j in range(n+1):
        for k in range(n-j+1):
            r=j+k-2
            want=F(0) if r<0 else F((-1)**r*comb(m+4,m-r)*harmonic(r,j),factorial(r))
            got=sum(a[i]*c[i][j]*c[n-i][k] for i in range(j,n-k+1))
            if got!=want:
                raise ArithmeticError((m,j,k,want,got))


def main():
    ctx.dps=100
    x=arb_poly([0,1])
    cover_halfline((x-1)**2+1)
    for bad in ((x-1)**2-1,(x-1)**2, (x-17)**2-1):
        try:
            cover_halfline(bad)
        except ArithmeticError:
            continue
        raise ArithmeticError('accepted nonpositive control')
    for m in range(1,38,2):
        verify(m)
    print('Positivity controls and all 19 exact angular identities passed.')


if __name__=='__main__':
    main()
