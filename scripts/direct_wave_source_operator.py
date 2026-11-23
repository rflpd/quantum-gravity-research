"""Equatorial inward-plunge source, arXiv:2608.17943v1 Eqs. 39-54.

M=1. Angular eigenvalue and equatorial harmonic/derivative are supplied by
the caller. No angular solver, trajectory integration or normalization mapping
to another paper is implied by this coefficient implementation.
"""
import numpy as np


def coefficients(r, a, energy, angular, omega, m, lam, s0, s1):
    if not 0 <= a < 1 or r <= 1+np.sqrt(1-a*a):
        raise ValueError('Require subextremal nonnegative spin and exterior radius')
    delta = r*r-2*r+a*a
    bcap = angular-a*energy
    p = energy*(r*r+a*a)-a*angular
    c = r*r+bcap*bcap
    radial = p*p-delta*c
    if radial < 0:
        raise ValueError('Radially forbidden point; no clipping of potential')
    v = np.sqrt(radial)
    tcap = a*bcap+(r*r+a*a)*p/delta
    b = a*omega-m
    k = (r*r+a*a)*omega-a*m
    lang = s1+b*s0
    norm = np.sqrt(2*np.pi)*tcap
    ann0 = -c*c/(2*norm*(p+v)**2)*((2*b-2j*a/r)*lang-lam*s0)
    amn1 = 1j*bcap*c/(norm*(p+v))*lang
    amn0 = amn1*(1j*k/delta+2/r)
    amm2 = bcap*bcap*s0/(2*norm)
    kdprime = (2*r*omega*delta-2*(r-1)*k)/delta**2
    amm0 = amm2*(-1j*kdprime-k*k/delta**2+2j*k/(r*delta))
    amm1 = 2*amm2*(1j*k/delta+1/r)
    xi0 = -(2*k*k+2j*(r-1)*k)/delta**2+(8j*omega*r+lam+2j*a*b/r)/delta
    xi1 = (r-1-1j*k)/delta-1/r
    return dict(a0=ann0+amn0+amm0, a1=amn1+amm1, a2=amm2,
                q0=ann0+amn0+amm2*xi0, q1=-amn1+2*amm2*xi1)


def apply_full(c, radial, first, second):
    return c['a0']*radial-c['a1']*first+c['a2']*second


def apply_reduced(c, radial, first):
    return c['q0']*radial+c['q1']*first
