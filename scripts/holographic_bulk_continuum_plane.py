"""Batched Cartesian-plane scalar and preparation stress for response integration."""
import numpy as np
from holographic_bulk_continuum_preparation import ContinuumPreparation
from holographic_bulk_regulated_quantum_ward import cross_kernel, NORMAL
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_heat_realspace import stress_from_jet


class ContinuumPlane(ContinuumPreparation):
    def plane(self, z, x, y, moment_order=24, batch=16):
        if z <= 0:
            raise ValueError('Positive radial coordinate required.')
        x, y = np.asarray(x), np.asarray(y)
        p, pz = cross_kernel(z, self.unique, self.weight)
        values = [p, pz]
        inside = z <= self.weight.radius
        if inside:
            values.extend(self.moments(z, moment_order))
        matrices = [a[self.inverse].reshape(self.shape) for a in values]
        tensor = np.zeros((3, 3, len(x), len(y)))
        square = np.zeros((len(x), len(y)))
        extra_trace = np.zeros_like(square)
        signs = np.repeat([-1, 1], len(self.bx)//2)
        for start in range(0, len(self.bx), batch):
            sl = slice(start, start+batch)
            bx, by, weights = self.bx[sl], self.by[sl], self.weights[sl]
            n = len(bx)
            c = np.exp(-.5*.16**2*self.k**2+1j*(x[None, :, None]-bx[:, None, None])*self.k)*self.wk/(2*np.pi)
            d = self.fy[sl, None, :]*np.exp(1j*y[None, :, None]*self.q)*self.wq/(2*np.pi)
            def transform(matrix, dx=0, dy=0):
                left = ((c*(1j*self.k)**dx).reshape(-1, len(self.k))@matrix).reshape(n, len(x), len(self.q))
                return (left@(d*(1j*self.q)**dy).transpose(0, 2, 1)).real
            psi = transform(matrices[0])
            field = np.sqrt(z)*psi
            gradient = np.sqrt(z)*np.stack((transform(matrices[1])+psi/(2*z),
                                            transform(matrices[0], dx=1), transform(matrices[0], dy=1)))
            tensor += np.einsum('abnxy,n->abxy', stress_from_jet(z, field, gradient), weights)
            square -= np.sqrt(2)*np.einsum('nxy,n->xy', field*field, weights)
            if not inside:
                continue
            mask = np.stack([cap_filter(y, int(s)) for s in signs[sl]])
            my = np.stack([mask_gradient(y) if s == -1 else -mask_gradient(-y) for s in signs[sl]])
            dx = x[None, :, None]-bx[:, None, None]
            dy = y[None, None, :]-by[:, None, None]
            heat = np.exp(-(dx*dx+dy*dy)/(2*.16**2))/(2*np.pi*.16**2)
            f = heat*mask[:, None, :]
            fx = -dx/.16**2*f
            fy = -dy/.16**2*f+heat*my[:, None, :]
            u, v, w = matrices[2:]
            div = f*(transform(w, dx=2)+transform(w, dy=2))
            div += fx*transform(w, dx=1)+fy*transform(w, dy=1)
            factor = -np.sqrt(2)*NORMAL
            tzz = factor*np.einsum('nxy,n->xy', f*transform(u)+div/2, weights)
            tensor[0, 0] += tzz
            for i in (0, 1):
                mixed = factor*z*np.einsum('nxy,n->xy', f*transform(v, dx=1-i, dy=i), weights)
                tensor[0, i+1] += mixed
                tensor[i+1, 0] += mixed
            extra_trace += z*z*tzz+factor*z**3*self.weight.base(z)[1]*np.einsum('nxy,n->xy', f*psi, weights)/2
        return tensor, square, extra_trace
