"""Stable positive-energy cap moments; frozen legacy helper is unchanged."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import erfcx,log_ndtr

from holographic_bulk_heat_preparation import GAP,cap_filter,log_half_legs


def cap_leg_stable(b,ell,energy,order=96):
    b = np.asarray(b,dtype=float)
    if np.any(b> -GAP) or not np.all(np.isfinite(b)):
        raise ValueError('Ket source centers must lie at or below -GAP')
    log_half_legs(b,ell,energy)
    a = (-GAP-b)/ell
    argument = (ell*energy-a)/np.sqrt(2)
    plateau = np.empty_like(b)
    positive = argument>=0
    plateau[positive] = .5*np.exp(-a[positive]**2/2-energy*GAP)*erfcx(argument[positive])
    plateau[~positive] = np.exp(energy*b[~positive]+.5*(energy*ell)**2+
                               log_ndtr(-np.sqrt(2)*argument[~positive]))
    nodes,weights = leggauss(order)
    y = -GAP+(nodes+1)*GAP/4
    weights = weights*GAP/4*cap_filter(y)
    integrand = np.exp(-(y[:,None]-b.ravel())**2/(2*ell**2)+energy*y[:,None])/(np.sqrt(2*np.pi)*ell)
    return plateau+(weights@integrand).reshape(b.shape)
