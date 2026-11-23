"""Adjoint Weyl-response densities at fixed radial and heat regulators."""
import numpy as np
from scipy.fft import fft2, ifft2, fftfreq
from numpy.polynomial.legendre import leggauss

from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter


def fields(source=3, size=65, length=10., order=12, epsilon=.005):
    d = length/size
    coords = np.arange(size)*d-length/2
    q = 2*np.pi*fftfreq(size, d)
    qx, qy = q[:,None], q[None,:]
    p2 = qx*qx+qy*qy
    p = np.sqrt(p2)
    C = -np.pi*p*(2+epsilon*p)/(1+epsilon*p)**2
    R = np.pi*p/(1+epsilon*p)**3
    J = np.pi*epsilon*((epsilon*p)**2+4*epsilon*p+7)/(4*(1+epsilon*p)**4)
    chi = cap_filter(coords)[None,:]
    a = .16**2/2
    nodes, weights = leggauss(order)
    heat, covariance, reference = (np.zeros((size,size)) for _ in range(3))
    bx, by, sw = source_grid(source, 2*source)
    for start in range(0, len(sw), 8):
        sl = slice(start, start+8)
        phases = np.exp(-1j*((bx[sl,None,None]+length/2)*qx
                            +(-np.abs(by[sl,None,None])+length/2)*qy))
        f = chi*ifft2(phases*np.exp(-a*p2)).real/d**2
        fh = fft2(f)
        gh = fft2(chi*ifft2(C*fh).real)
        w = 2*sw[sl,None,None]
        for node, weight in zip(nodes, weights):
            t, wt = a*(node+1)/2, a*weight/2
            ph = np.exp(-(a-t)*p2)*gh
            qh = np.exp(-t*p2)*phases/d**2
            integrand = (-ifft2(ph).real*ifft2(-p2*qh).real
                         -ifft2(qh).real*ifft2(-p2*ph).real)
            heat += np.sum(w*wt*integrand, axis=0)
        term = f*ifft2((R+p2*J)*fh).real
        for momentum in (qx,qy):
            term -= ifft2(1j*momentum*fh).real*ifft2(1j*momentum*J*fh).real
        covariance += np.sum(w*term, axis=0)
        reference += np.sum(-w*(7*np.pi*epsilon/8)*ifft2(-p2*fft2(f*f)).real, axis=0)
    reflection = (-np.arange(size)) % size
    result = {name: value+value[:,reflection]
              for name,value in zip(('heat','covariance','reference'), (heat,covariance,reference))}
    result['identity_trace'] = -(result['heat']+result['covariance'])/(2*np.sqrt(2))
    result['curvature_trace'] = result['identity_trace']+result['reference']/(2*np.sqrt(2))
    return coords, result
