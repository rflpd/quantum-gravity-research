"""Analytic exterior kernel majorant; float outputs are NOT interval certificates.

See docs/holographic_bulk_exterior_tail_feasibility_20261015.md.
This bounds only the kernel factor, not the source norm or the metric error.
"""
import math

import numpy as np


def rational_pairs(t):
    """pi*lambda_j/t^2 = A_j(t) + r*B_j(t), with t=exp(-r).

    Accept symbolic or scalar t so the same expressions can be checked exactly.
    """
    a0 = 6*t*(t**4-3*t**3+13*t**2-3*t+4)/((1-t)**4*(1+t)**5)
    b0 = -36*t**2*(1+t**2)/((1-t)**5*(1+t)**5)
    a1 = t*(t**5+t**4-26*t**3+22*t**2-47*t+1)/((1-t)**4*(1+t)**5)
    b1 = 6*t*(t**4+6*t**2+1)/((1-t)**5*(1+t)**5)
    a2 = (t**7+t**6-5*t**5-5*t**4+37*t**3-11*t**2+3*t+3)/(2*(1-t)**4*(1+t)**5)
    b2 = -6*t**2*(1+t**2)/((1-t)**5*(1+t)**5)
    return ((a0, b0), (a1, b1), (a2, b2))


def eigenvalues(distance):
    if not math.isfinite(distance) or distance <= 0:
        raise ValueError('Require a finite positive separation.')
    t = math.exp(-distance)
    return np.array([(a+distance*b)*t*t/math.pi for a, b in rational_pairs(t)])


def majorant_terms(u):
    """Positive algebraic terms for C*pi, accepting interval arithmetic."""
    c0 = (6*u*(u**4+3*u**3+13*u**2+3*u+4)/(1-u)**4
          +36*u**2*(1+u**2)/(1-u)**5)
    c1 = (u*(u**5+u**4+26*u**3+22*u**2+47*u+1)/(1-u)**4
          +6*u*(u**4+6*u**2+1)/(1-u)**5)
    c2 = ((u**7+u**6+5*u**5+5*u**4+37*u**3+11*u**2+3*u+3)/(2*(1-u)**4)
          +6*u**2*(1+u**2)/(1-u)**5)
    return c0, c1, c2


def majorant_constant(distance0):
    """Analytically k(r)<=C*(1+r)*exp(-2r) for r>=distance0.

    Ordinary float evaluation estimates C; outward rounding is still required
    before calling a resulting numerical tolerance a rigorous certificate.
    """
    if not math.isfinite(distance0) or distance0 <= 0:
        raise ValueError('Require a finite positive majorant start.')
    return max(majorant_terms(math.exp(-distance0)))/math.pi


def exterior_kernel_tail_squared(z, radius, distance, distance0=1.):
    """Analytic bound formula for integral_{s>R,r>D} k(r)^2 dvol.

    Requires D beyond the shell/collar crossing and majorant start.
    This is neither a stress bound nor an error bound for an entropy.
    """
    if not all(math.isfinite(v) for v in (z, radius, distance)) or not z > radius > 0:
        raise ValueError('Require finite z>R>0 and finite cutoff.')
    c = majorant_constant(distance0)
    if distance < max(distance0, math.log(z/radius)):
        raise ValueError('Cutoff must exceed the crossing and majorant start.')
    polynomial = (1+distance)**2/3+2*(1+distance)/9+2/27
    return math.pi*(z/radius)*c*c*math.exp(-3*distance)*polynomial
