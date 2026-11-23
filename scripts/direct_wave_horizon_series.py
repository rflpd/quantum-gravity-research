"""Frobenius expansion of H after removing the ingoing horizon factor."""
import numpy as np
from numpy.polynomial import Polynomial as P


def equation(a, omega, m, lam):
    if not 0 <= a < 1:
        raise ValueError('Subextremal nonnegative spin required')
    root = np.sqrt(1-a*a)
    rp = 1+root
    r = P([rp, 1])
    delta = P([0, 2*root, 1])
    d = r*r+a*a
    k = omega-m*a/(2*rp)
    cap = 2*delta.deriv()-1j*k*d
    wave = omega*d-a*m
    aa = delta*delta
    bb = delta*(2*cap-delta.deriv())
    cc = delta*cap.deriv()+cap*cap-2*cap*delta.deriv()+wave*wave+2j*delta.deriv()*wave-delta*(8j*omega*r+lam)
    # The constant is analytically zero by the ingoing indicial equation.
    assert abs(cc.coef[0]) < 1e-10
    return P(aa.coef[1:]), P(bb.coef[1:]), P(cc.coef[1:])


def series(a, omega, m, lam, order=8):
    if order < 0:
        raise ValueError('Nonnegative order required')
    aa, bb, cc = equation(a, omega, m, lam)
    values = np.zeros(order+1, complex)
    values[0] = 1
    for n in range(order):
        h = P(values)
        residual = aa*h.deriv(2)+bb*h.deriv()+cc*h
        term = residual.coef[n] if n < len(residual.coef) else 0
        denominator = (n+1)*(n*aa.coef[1]+bb.coef[0])
        if abs(denominator) < 1e-12:
            raise ValueError('Degenerate recurrence')
        values[n+1] = -term/denominator
    return P(values)
