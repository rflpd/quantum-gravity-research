"""Differentiate field legs before multiplying; retain all product modes."""
import numpy as np
from scipy.fft import fft2, ifft2
from holographic_bulk_local_quantum_ward import LocalContraction
from holographic_bulk_regulated_quantum_ward import cross_kernel
from holographic_bulk_heat_preparation import cap_filter


def spatial_stress_derivative(z, psi_hat, radial_hat, kx, ky):
    """Return sum_j partial_j T_ja for one or batched scalar field legs.

    radial_hat represents phi_z/sqrt(z). No scalar field equation is used.
    Output excludes the connected Wick coefficient and source weights.
    """
    hats = (radial_hat, 1j*kx*psi_hat, 1j*ky*psi_hat)
    fields = [ifft2(h).real for h in hats]
    psi = ifft2(psi_hat).real
    result = np.zeros_like(np.stack(fields, axis=-3))
    for j, k in ((1, kx), (2, ky)):
        dj = [ifft2(1j*k*h).real for h in hats]
        kinetic_derivative = z*sum(a*b for a, b in zip(fields, dj))-.75*psi*fields[j]/z
        for a in range(3):
            part = z*(dj[j]*fields[a]+fields[j]*dj[a])
            if a == j:
                part = part-kinetic_derivative
            result[..., a, :, :] += part
    return result


class DealiasedContraction(LocalContraction):
    def spatial_divergence(self, z):
        P, Pz = cross_kernel(z, self.p, self.weight)
        result = np.zeros((3, self.size, self.size))
        for start in range(0, len(self.weights), 8):
            sl = slice(start, start+8)
            phase = np.exp(-1j*((self.bx[sl, None, None]+self.length/2)*self.kx+
                               (self.by[sl, None, None]+self.length/2)*self.ky))
            heat = ifft2(phase*np.exp(-.16**2*self.p**2/2)).real/self.d**2
            mask = np.stack([cap_filter(self.xy, int(s)) for s in self.signs[sl]])
            fh = fft2(heat*mask[:, None, :])
            derivative = spatial_stress_derivative(z, fh*P, fh*(Pz+P/(2*z)), self.kx, self.ky)
            result -= np.sqrt(2)*np.einsum('b,baij->aij', self.weights[sl], derivative)
        return result


def calculate(config):
    calc = DealiasedContraction(**config)
    rows = []
    step = 5e-6
    for z in (.03, .16, .28):
        center, A = calc.fields(z)
        plus, _ = calc.fields(z+step)
        minus, _ = calc.fields(z-step)
        old = calc.divergence(z, center, plus, minus, step)
        aliased = np.stack([ifft2(1j*calc.kx*fft2(center[1, a])+
                                  1j*calc.ky*fft2(center[2, a])).real for a in range(3)])
        # Replace only the spatial derivative, preserving all other ingredients.
        new = old+z**4*(calc.spatial_divergence(z)-aliased)
        prep = np.sqrt(2)*z**5*A/2
        scale = np.maximum(np.max(abs(new), axis=(1, 2)), np.max(abs(prep), axis=(1, 2)))
        scale = np.maximum(scale, 1e-14)
        rows.append(dict(z=z, step=step, scale=scale.tolist(),
                         original_relative=(np.max(abs(old+prep), axis=(1, 2))/scale).tolist(),
                         dealiased_relative=(np.max(abs(new+prep), axis=(1, 2))/scale).tolist()))
    return dict(config=config, rows=rows)
