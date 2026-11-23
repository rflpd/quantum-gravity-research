"""Spatially resolved connected stress and preparation divergence on a torus."""
import numpy as np
from scipy.fft import fft2, ifft2, fftfreq
from holographic_bulk_regulated_quantum_ward import cross_kernel, NORMAL
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter


class LocalContraction:
    def __init__(self, source=8, size=129, length=10., radial_order=36):
        if size % 2 != 1:
            raise ValueError('Use odd grids to avoid a Nyquist derivative ambiguity.')
        self.size, self.length = size, length
        self.d = length/size
        self.xy = np.arange(size)*self.d-length/2
        q = 2*np.pi*fftfreq(size, self.d)
        self.kx, self.ky = np.meshgrid(q, q, indexing='ij')
        self.p = np.hypot(self.kx, self.ky)
        self.weight = CollarWeight(.04, .4, radial_order)
        bx, by, weights = source_grid(source, 2*source)
        self.bx = np.tile(bx, 2)
        self.by = np.concatenate((by, -by))
        self.weights = np.tile(weights, 2)
        self.signs = np.repeat([-1, 1], len(by))

    def fields(self, z):
        P, Pz = cross_kernel(z, self.p, self.weight)
        stress = np.zeros((3, 3, self.size, self.size))
        A = np.zeros((3, self.size, self.size))
        for start in range(0, len(self.weights), 8):
            sl = slice(start, start+8)
            phase = np.exp(-1j*((self.bx[sl, None, None]+self.length/2)*self.kx +
                               (self.by[sl, None, None]+self.length/2)*self.ky))
            heat = ifft2(phase*np.exp(-.16**2*self.p**2/2)).real/self.d**2
            mask = np.stack([cap_filter(self.xy, int(s)) for s in self.signs[sl]])
            f = heat*mask[:, None, :]
            fh = fft2(f)
            psi = ifft2(fh*P).real
            dz = ifft2(fh*Pz).real+psi/(2*z)
            dx = ifft2(fh*P*1j*self.kx).real
            dy = ifft2(fh*P*1j*self.ky).real
            derivatives = np.stack((dz, dx, dy), axis=1)
            w = self.weights[sl]
            kinetic = z*np.sum(derivatives**2, axis=1)-.75*psi**2/z
            for a in range(3):
                A[a] += 2*NORMAL*self.weight.base(z)[1]*np.einsum('b,bij,bij->ij', w, f, derivatives[:, a])
                for b in range(3):
                    product = z*derivatives[:, a]*derivatives[:, b]
                    if a == b:
                        product = product-kinetic/2
                    stress[a, b] -= np.sqrt(2)*np.einsum('b,bij->ij', w, product)
        return stress, A

    def divergence(self, z, center, plus, minus, step):
        result = (plus[0]-minus[0])/(2*step)
        for a in range(3):
            result[a] += ifft2(1j*self.kx*fft2(center[1, a])+
                               1j*self.ky*fft2(center[2, a])).real
        result *= z**4
        result[0] += z**3*(center[1, 1]+center[2, 2])
        result[1:] -= z**3*center[0, 1:]
        return result


def calculate(config):
    calculator = LocalContraction(**config)
    rows = []
    for z in (.03, .16, .28):
        stress, A = calculator.fields(z)
        prep = np.sqrt(2)*z**5*A/2
        tests = []
        for step in (1e-5, 5e-6):
            plus = calculator.fields(z+step)[0]
            minus = calculator.fields(z-step)[0]
            bulk = calculator.divergence(z, stress, plus, minus, step)
            norm = np.maximum(np.max(abs(bulk), axis=(1, 2)), np.max(abs(prep), axis=(1, 2)))
            residual = np.max(abs(bulk+prep), axis=(1, 2))/np.maximum(norm, 1e-14)
            tests.append(dict(step=step, component_max_relative=residual.tolist(),
                              component_scale=norm.tolist()))
        rows.append(dict(z=z, tests=tests, stress_max=np.max(abs(stress), axis=(2, 3)).tolist()))
    return dict(config=config, rows=rows)
