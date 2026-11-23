"""Trace-only equivalent of the full preparation tensor contraction."""
import numpy as np
from scipy.fft import fft, ifft, ifft2
from holographic_bulk_preparation_tail import TailContraction, tail_moments
from holographic_bulk_regulated_quantum_ward import cross_kernel, NORMAL
from holographic_bulk_heat_preparation import cap_filter


class TraceSource(TailContraction):
    def traces(self, z, order=24):
        U, _, W = tail_moments(z, self.p, self.weight, order)
        P = cross_kernel(z, self.p, self.weight)[0]
        scalar = np.zeros_like(self.p)
        preparation = np.zeros_like(self.p)
        q = self.kx[:, 0]
        heat = np.exp(-.16**2*q*q/2)/self.d
        for start in range(0, len(self.weights), 8):
            sl = slice(start, start+8)
            fxh = np.exp(-1j*(self.bx[sl, None]+self.length/2)*q)*heat
            gyh = np.exp(-1j*(self.by[sl, None]+self.length/2)*q)*heat
            mask = np.stack([cap_filter(self.xy, int(s)) for s in self.signs[sl]])
            fy = ifft(gyh, axis=-1).real*mask
            fyh = fft(fy, axis=-1)
            fx = ifft(fxh, axis=-1).real
            f = fx[:, :, None]*fy[:, None, :]
            fh = fxh[:, :, None]*fyh[:, None, :]
            dx = ifft(1j*q*fxh, axis=-1).real[:, :, None]*fy[:, None, :]
            dy = fx[:, :, None]*ifft(1j*q*fyh, axis=-1).real[:, None, :]
            div = f*ifft2(-self.p**2*W*fh).real
            div += dx*ifft2(1j*self.kx*W*fh).real
            div += dy*ifft2(1j*self.ky*W*fh).real
            product = f*ifft2(U*fh).real+div/2
            preparation -= np.sqrt(2)*NORMAL*z*z*np.einsum('b,bij->ij', self.weights[sl], product)
            source_product = f*ifft2(P*fh).real
            scalar -= np.sqrt(2)*NORMAL*z**3*self.weight.base(z)[1]*np.einsum('b,bij->ij', self.weights[sl], source_product)/2
        return scalar, preparation
