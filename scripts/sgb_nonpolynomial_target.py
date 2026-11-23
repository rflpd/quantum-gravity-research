"""Closed-form rational field, independent of spectral solution coefficients."""
import mpmath as mp
import sympy as s


def symbolic_fields(a, r, u, p):
    x = p/r
    q = ((r*r-2*r+a*a)/r**2)**3/(1+25*(x-s.Rational(1, 2))**2)
    h1 = x*x*q*s.legendre(2, u)
    h2 = 2*x*q*s.legendre(4, u)
    h3 = -h1
    return [h1, h2, h3, h3+x*x*(1-u*u)*q*s.legendre(4, u)]


def numeric_fields(a, r, u, p):
    x = p/r
    q = (1-2/r+(a/r)**2)**3/(1+25*(x-mp.mpf('0.5'))**2)
    p2 = (3*u*u-1)/2
    p4 = (35*u**4-30*u*u+3)/8
    h1 = x*x*q*p2
    h2 = 2*x*q*p4
    h3 = -h1
    return [h1, h2, h3, h3+x*x*(1-u*u)*q*p4]


def jets(a, r, u, p):
    values = []
    for index in range(4):
        def field(radial, angular):
            return numeric_fields(a, radial, angular, p)[index]
        values.extend(mp.diff(field, (r, u), order)
                      for order in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)))
    return values
