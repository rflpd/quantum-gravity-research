"""Opt-in LP64 OpenBLAS products; never replace the process-wide BLAS backend."""
import ctypes as ct
from pathlib import Path

import numpy as np

from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing


class LocalBlas:
    def __init__(self, library):
        self.path = Path(library).resolve(strict=True)
        self.lib = ct.CDLL(str(self.path), mode=ct.RTLD_LOCAL)
        self.lib.openblas_get_config.restype = ct.c_char_p
        self.lib.openblas_get_num_threads.restype = ct.c_int
        self.config = self.lib.openblas_get_config().decode('ascii')
        if 'USE64BITINT' in self.config:
            raise ValueError('Require LP64, not ILP64 BLAS.')
        self.require_single_thread()
        self.pointer = ct.POINTER(ct.c_double)
        self.gemm = self.lib.cblas_dgemm
        self.gemm.argtypes = ([ct.c_int]*6 + [ct.c_double, self.pointer,
                            ct.c_int, self.pointer, ct.c_int, ct.c_double,
                            self.pointer, ct.c_int])
        self.gemm.restype = None

    def require_single_thread(self):
        if self.lib.openblas_get_num_threads() != 1:
            raise ValueError('Local OpenBLAS must use exactly one thread.')

    def product(self, a, b):
        self.require_single_thread()
        a, b = np.asarray(a), np.asarray(b)
        if a.dtype != np.float64 or b.dtype != np.float64:
            raise ValueError('Require float64 inputs without implicit conversion.')
        if a.ndim != 2 or b.ndim != 2 or a.shape[1] != b.shape[0]:
            raise ValueError('Require compatible two-dimensional matrices.')
        m, k = a.shape
        n = b.shape[1]
        if max(m, n, k) > np.iinfo(np.int32).max:
            raise ValueError('Matrix dimensions exceed LP64 BLAS limits.')
        out = np.zeros((m, n))
        if not (m and n and k):
            return out
        a, b = np.ascontiguousarray(a), np.ascontiguousarray(b)
        self.gemm(101, 111, 111, m, n, k, 1.,
                  a.ctypes.data_as(self.pointer), k,
                  b.ctypes.data_as(self.pointer), n, 0.,
                  out.ctypes.data_as(self.pointer), n)
        return out


class LocalBlasExterior(ExteriorFourierRing):
    def __init__(self, *, library, **kwargs):
        self.local_blas = LocalBlas(library)
        super().__init__(**kwargs)

    def jets(self, z, xy, batch=16):
        # Deliberate frozen-reference copy: only the three matrix products differ.
        xy = np.asarray(xy, dtype=float)
        if xy.ndim != 2 or xy.shape[1] != 2 or len(xy) == 0 or not np.all(np.isfinite(xy)):
            raise ValueError('Require a nonempty finite array of paired planar points.')
        if isinstance(batch, bool) or not isinstance(batch, (int, np.integer)) or batch < 1:
            raise ValueError('Require a positive integer leg batch.')
        p, pz = self.multipliers(z)
        k, q = self.pk, self.pq
        density = np.exp(-.5*.16**2*k*k)*self.wk[self.ik]/np.pi
        yphase = np.exp(1j*xy[:, 1, None]*q)*self.wq[self.iq]/np.pi
        for start in range(0, len(self.bx), batch):
            sl = slice(start, start+batch)
            phase = (xy[None, :, 0, None]-self.bx[sl, None, None])*k
            c0 = np.cos(phase)*density
            c1 = -k*np.sin(phase)*density
            dy = self.fy[sl][:, self.iq][:, None, :]*yphase
            d0 = np.ascontiguousarray(dy.real)
            d1 = np.ascontiguousarray((dy*(1j*q)).real)
            shape = (len(self.bx[sl]), len(xy), len(q))
            left = self.local_blas.product(c0.reshape(-1, len(k)), p).reshape(shape)
            psi = np.sum(left*d0, axis=-1)
            derivative_z = np.sum(self.local_blas.product(c0.reshape(-1, len(k)), pz).reshape(shape)*d0, axis=-1)
            derivative_x = np.sum(self.local_blas.product(c1.reshape(-1, len(k)), p).reshape(shape)*d0, axis=-1)
            derivative_y = np.sum(left*d1, axis=-1)
            field = np.sqrt(z)*psi
            gradient = np.sqrt(z)*np.stack((derivative_z+psi/(2*z), derivative_x, derivative_y))
            yield self.weights[sl], field, gradient
