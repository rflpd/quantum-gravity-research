"""Actual preparation tensor from three radial moments of the cross-kernel."""
import numpy as np
from scipy.fft import fft2, ifft2
from numpy.polynomial.legendre import leggauss
from holographic_bulk_local_quantum_ward import LocalContraction
from holographic_bulk_regulated_quantum_ward import cross_kernel, NORMAL
from holographic_bulk_heat_preparation import cap_filter


def tail_moments(z, p, weight, order=24):
    if not 0 <= z <= weight.radius:
        raise ValueError('Tail evaluation requires 0 <= z <= R.')
    unique, inverse = np.unique(p, return_inverse=True)
    U, V, W = (np.zeros_like(unique) for _ in range(3))
    nodes, weights = leggauss(order)
    edges = sorted(set((z, max(z, weight.radius/2), weight.radius)))
    for lo, hi in zip(edges[:-1], edges[1:]):
        radii = lo+(nodes+1)*(hi-lo)/2
        measure = weights*(hi-lo)/2
        for r, dr in zip(radii, measure):
            P, Pz = cross_kernel(r, unique, weight)
            factor = dr*weight.base(r)[1]
            U += factor*(r*Pz+P/2)
            V += factor*P
            W += factor*(r*r-z*z)*P
    return tuple(a[inverse].reshape(p.shape) for a in (U, V, W))


def tensor_products(z, fh, U, V, W, kx, ky):
    """Covariant Tzz and Tzi/z per source, including Wick prefactor."""
    f = ifft2(fh).real
    wu = ifft2(fh*U).real
    div = f*ifft2(-(kx*kx+ky*ky)*fh*W).real
    tangents = []
    for k in (kx, ky):
        div += ifft2(1j*k*fh).real*ifft2(1j*k*fh*W).real
        tangents.append(f*ifft2(1j*k*fh*V).real)
    return -np.sqrt(2)*NORMAL*np.stack((f*wu+div/2, *tangents), axis=-3)


class TailContraction(LocalContraction):
    def preparation_tensor(self, z, order=24):
        U, V, W = tail_moments(z, self.p, self.weight, order)
        P = cross_kernel(z, self.p, self.weight)[0] if z else np.zeros_like(self.p)
        result = np.zeros((3, self.size, self.size))
        source_trace = np.zeros((self.size, self.size))
        for start in range(0, len(self.weights), 8):
            sl = slice(start, start+8)
            phase = np.exp(-1j*((self.bx[sl, None, None]+self.length/2)*self.kx+
                               (self.by[sl, None, None]+self.length/2)*self.ky))
            heat = ifft2(phase*np.exp(-.16**2*self.p**2/2)).real/self.d**2
            mask = np.stack([cap_filter(self.xy, int(s)) for s in self.signs[sl]])
            fh = fft2(heat*mask[:, None, :])
            products = tensor_products(z, fh, U, V, W, self.kx, self.ky)
            result += np.einsum('b,baij->aij', self.weights[sl], products)
            product = ifft2(fh).real*ifft2(fh*P).real
            source_trace -= np.sqrt(2)*NORMAL*z**3*self.weight.base(z)[1]*np.einsum('b,bij->ij', self.weights[sl], product)/2
        return result, source_trace
