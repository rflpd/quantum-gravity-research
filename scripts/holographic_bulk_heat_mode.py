"""Position-space Duhamel kernel for a plane-wave Weyl perturbation."""

import numpy as np
from holographic_bulk_nonuniform_trace import divided


def position_kernel(x, b, momentum, ell, order=96):
    x, b, momentum = map(np.asarray, (x, b, momentum))
    u = x-b
    a = ell*ell/2
    p2 = float(momentum@momentum)
    nodes, weights = np.polynomial.legendre.leggauss(order)
    v, weights = (nodes+1)/2, weights/2
    heat = np.exp(-float(u@u)/(4*a))/(4*np.pi*a)
    phase = np.exp(-a*v*(1-v)*p2+1j*((1-v)*(momentum@x)+v*(momentum@b)))
    polynomial = (2-float(u@u)/(2*a)+1j*(1-2*v)*(momentum@u)
                  +a*((1-v)**2+v*v)*p2)
    return heat*np.dot(weights, phase*polynomial)


def fourier_kernel(x, b, momentum, ell, order=144):
    x, b, momentum = map(np.asarray, (x, b, momentum))
    nodes, weights = np.polynomial.legendre.leggauss(order)
    limit = 10/ell+float(np.linalg.norm(momentum))
    k = limit*nodes
    w = limit*weights/(2*np.pi)
    kx, ky = k[:, None], k[None, :]
    r2 = kx*kx+ky*ky
    s2 = (kx-momentum[0])**2+(ky-momentum[1])**2
    e = divided(ell*ell*r2, ell*ell*s2, ell)
    u = x-b
    phase = np.exp(1j*(kx*u[0]+ky*u[1]+momentum@b))
    return w@((r2+s2)*e*phase)@w
