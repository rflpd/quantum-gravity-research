"""Contiguous real plane contractions; frozen predecessor retained for comparison."""
import numpy as np
from holographic_bulk_continuum_preparation import ContinuumPreparation
from holographic_bulk_regulated_quantum_ward import cross_kernel, NORMAL
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_heat_realspace import stress_from_jet


class BlasContinuumPlane(ContinuumPreparation):
    def plane(self, z, x, y, moment_order=24, batch=16):
        if z <= 0:
            raise ValueError('Positive radial coordinate required.')
        x, y = np.asarray(x), np.asarray(y)
        ik, iq = self.k > 0, self.q > 0
        k, q = self.k[ik], self.q[iq]
        p, pz = cross_kernel(z, self.unique, self.weight)
        values = [p, pz]
        inside = z <= self.weight.radius
        if inside:
            values.extend(self.moments(z, moment_order))
        matrices = [a[self.inverse].reshape(self.shape)[np.ix_(ik, iq)] for a in values]
        tensor = np.zeros((3, 3, len(x), len(y)))
        square = np.zeros((len(x), len(y)))
        extra = np.zeros_like(square)
        signs = np.repeat([-1, 1], len(self.bx)//2)
        for start in range(0, len(self.bx), batch):
            sl = slice(start, start+batch)
            bx, by, weights = self.bx[sl], self.by[sl], self.weights[sl]
            n = len(bx)
            phase = (x[None, :, None]-bx[:, None, None])*k
            density = np.exp(-.5*.16**2*k*k)*self.wk[ik]/np.pi
            c = (np.cos(phase)*density, -k*np.sin(phase)*density, -k*k*np.cos(phase)*density)
            dyphase = self.fy[sl][:, iq][:, None, :]*np.exp(1j*y[None, :, None]*q)*self.wq[iq]/np.pi
            d = tuple(np.ascontiguousarray((dyphase*(1j*q)**a).real) for a in range(3))
            left_cache = {}
            def transform(matrix, dx=0, dy=0):
                key = (id(matrix), dx)
                if key not in left_cache:
                    left_cache[key] = (c[dx].reshape(-1, len(k))@matrix).reshape(n, len(x), len(q))
                left = left_cache[key]
                return left@d[dy].transpose(0, 2, 1)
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
            extra += z*z*tzz+factor*z**3*self.weight.base(z)[1]*np.einsum('nxy,n->xy', f*psi, weights)/2
        return tensor, square, extra
