"""Continuous Fourier evaluation at paired points sharing an exterior depth.

No periodic box or source compression. Fourier/cap quadrature is an
approximation to the same continuous capped boundary legs as the image method.
"""
import numpy as np

from holographic_bulk_continuum_collar import ContinuumCollar
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_heat_realspace import stress_from_jet
from holographic_bulk_regulated_quantum_ward import NORMAL


class ExteriorFourierRing(ContinuumCollar):
    def __init__(self, source=16, order=16, cutoff=128., radial_order=36, transition=64):
        super().__init__(source=source, order=order, cutoff=cutoff,
                         radial_order=radial_order, transition=transition)
        self.weight.normalization = CollarWeight(.04, .4, 36).normalization
        self.ik, self.iq = self.k > 0, self.q > 0
        self.pk, self.pq = self.k[self.ik], self.q[self.iq]
        self.momentum = np.hypot(self.pk[:, None], self.pq[None, :])

    def multipliers(self, z):
        if not np.isfinite(z) or z <= self.weight.radius:
            raise ValueError('Exterior spectral images require finite z>R.')
        value = np.zeros_like(self.momentum)
        radial_weights = self.weight.measure*self.weight.base(self.weight.z)[0]
        for r, weight in zip(self.weight.z, radial_weights):
            value += NORMAL*weight/2*(np.exp(-self.momentum*(z-r))
                                      +np.exp(-self.momentum*(z+r)))
        return value, -self.momentum*value

    def jets(self, z, xy, batch=16):
        """Yield original weights and scalar jets, with axes (leg,point)."""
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
            left = (c0.reshape(-1, len(k))@p).reshape(shape)
            psi = np.sum(left*d0, axis=-1)
            derivative_z = np.sum((c0.reshape(-1, len(k))@pz).reshape(shape)*d0, axis=-1)
            derivative_x = np.sum((c1.reshape(-1, len(k))@p).reshape(shape)*d0, axis=-1)
            derivative_y = np.sum(left*d1, axis=-1)
            field = np.sqrt(z)*psi
            gradient = np.sqrt(z)*np.stack((derivative_z+psi/(2*z), derivative_x, derivative_y))
            yield self.weights[sl], field, gradient

    def stress_points(self, z, xy, batch=16):
        tensor = np.zeros((len(xy), 3, 3))
        square = np.zeros(len(xy))
        for weights, field, gradient in self.jets(z, xy, batch):
            tensor += np.einsum('abnm,n->mab', stress_from_jet(z, field, gradient), weights)
            square -= np.sqrt(2)*np.einsum('nm,n->m', field*field, weights)
        return tensor, square

    def legs(self, z, x, y):
        rows = list(self.jets(z, [[x, y]]))
        return (np.concatenate([r[1][:, 0] for r in rows]),
                np.concatenate([r[2][:, :, 0] for r in rows], axis=1))

    def stress(self, z, x, y):
        tensor, square = self.stress_points(z, [[x, y]])
        return tensor[0], float(square[0])
