"""Nonperiodic preparation stress with exact external heat/cap source factors."""
from functools import lru_cache
import numpy as np
from holographic_bulk_continuum_collar import ContinuumCollar
from holographic_bulk_preparation_tail import tail_moments
from holographic_bulk_regulated_quantum_ward import cross_kernel, NORMAL
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_heat_preparation import cap_filter


class ContinuumPreparation(ContinuumCollar):
    def factors(self, x, y):
        c = np.exp(-.5*.16**2*self.k**2+1j*(x-self.bx[:, None])*self.k)*self.wk/(2*np.pi)
        d = self.fy*np.exp(1j*self.q*y)*self.wq/(2*np.pi)
        return c, d

    def source(self, x, y):
        n = len(self.bx)//2
        masks = np.repeat([cap_filter(y), cap_filter(-y)], n)
        mask_y = np.repeat([mask_gradient(y), -mask_gradient(-y)], n)
        heat = np.exp(-((x-self.bx)**2+(y-self.by)**2)/(2*.16**2))/(2*np.pi*.16**2)
        f = heat*masks
        return f, np.stack((-(x-self.bx)/.16**2*f,
                            -(y-self.by)/.16**2*f+heat*mask_y))

    @lru_cache(maxsize=3)
    def moments(self, z, order):
        return tail_moments(z, self.unique, self.weight, order)

    def preparation(self, z, x, y, order=24):
        if not 0 < z <= self.weight.radius:
            raise ValueError('Preparation evaluation requires 0 < z <= R.')
        u, v, w = self.moments(z, order)
        c, d = self.factors(x, y)
        def contract(a, dx=0, dy=0):
            matrix = a[self.inverse].reshape(self.shape)
            return np.sum(((c*(1j*self.k)**dx)@matrix)*d*(1j*self.q)**dy, axis=1).real
        f, grad = self.source(x, y)
        div = f*(contract(w, dx=2)+contract(w, dy=2))
        div += grad[0]*contract(w, dx=1)+grad[1]*contract(w, dy=1)
        coefficient = -np.sqrt(2)*NORMAL
        tensor = np.zeros((3, 3))
        tensor[0, 0] = coefficient*np.sum(self.weights*(f*contract(u)+div/2))
        for i in (0, 1):
            value = coefficient*z*np.sum(self.weights*f*contract(v, dx=1-i, dy=i))
            tensor[0, i+1] = tensor[i+1, 0] = value
        p = cross_kernel(z, self.unique, self.weight)[0]
        source_trace = coefficient*z**3*self.weight.base(z)[1]*np.sum(self.weights*f*contract(p))/2
        return tensor, float(source_trace)

    def inversion_error(self, x, y):
        c, d = self.factors(x, y)
        reconstructed = (np.sum(c, axis=1)*np.sum(d, axis=1)).real
        exact = self.source(x, y)[0]
        # Absolute heat-peak normalization also makes sense inside the gap.
        return float(np.max(abs(reconstructed-exact))*(2*np.pi*.16**2))

    def expected_preparation_divergence(self, z, x, y):
        f = self.source(x, y)[0]
        _, gradient = self.legs(z, x, y)
        j = NORMAL*z**2.5*self.weight.base(z)[1]*f
        return np.sqrt(2)*z*z*np.sum(self.weights*j*gradient, axis=1)
