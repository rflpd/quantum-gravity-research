"""Continuous Fourier scalar legs, including the inhomogeneous radial collar."""
import numpy as np
from scipy.special import erfcx
from holographic_bulk_radial_source_contraction import grid
from holographic_bulk_heat_preparation import GAP, cap_filter
from holographic_bulk_metric import source_grid
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_regulated_quantum_ward import cross_kernel
from holographic_bulk_heat_realspace import stress_from_jet


def cap_transform(q, b, ell=.16, order=64):
    """Ket Fourier amplitudes; analytic half-line plus compact cap transition."""
    q, b = np.asarray(q)[:, None], np.asarray(b)[None, :]
    if np.any(b > -GAP+1e-14):
        raise ValueError('Ket centers must lie below -GAP.')
    a = (-GAP-b)/ell
    full = np.exp(-1j*q*b-.5*ell**2*q*q)
    tail = .5*np.exp(-a*a/2+1j*q*GAP)*erfcx((a+1j*ell*q)/np.sqrt(2))
    y, w = grid((-GAP, -GAP/2), (order,))
    gaussian = np.exp(-(y[:, None]-b)**2/(2*ell**2))/(np.sqrt(2*np.pi)*ell)
    return (full-tail+(np.exp(-1j*q*y)*(w*cap_filter(y)))@gaussian).T


def momentum_grid(cutoff, width, order):
    edges = sorted(set([0., .25, 1., cutoff]+list(np.arange(width, cutoff, width))))
    q, w = grid(edges, [order]*(len(edges)-1))
    return np.concatenate((-q[::-1], q)), np.concatenate((w[::-1], w))


class ContinuumCollar:
    def __init__(self, source=16, order=12, cutoff=128., radial_order=36, transition=64):
        self.weight = CollarWeight(.04, .4, radial_order)
        bx, by, w = source_grid(source, 2*source)
        self.bx = np.tile(bx, 2)
        self.by = np.concatenate((by, -by))
        self.weights = np.tile(w, 2)
        self.k, self.wk = momentum_grid(48., 4., order)
        self.q, self.wq = momentum_grid(cutoff, 8., order)
        fy = cap_transform(self.q, by, order=transition)
        self.fy = np.concatenate((fy, fy.conj()))
        p = np.hypot(self.k[:, None], self.q[None, :])
        self.shape = p.shape
        self.unique, self.inverse = np.unique(p, return_inverse=True)

    def legs(self, z, x, y):
        if z <= 0:
            raise ValueError('Observation requires z > 0.')
        p, pz = cross_kernel(z, self.unique, self.weight)
        p = p[self.inverse].reshape(self.shape)
        pz = pz[self.inverse].reshape(self.shape)
        c = np.exp(-.5*.16**2*self.k**2+1j*(x-self.bx[:, None])*self.k)*self.wk/(2*np.pi)
        d = self.fy*np.exp(1j*self.q*y)*self.wq/(2*np.pi)
        cp = c@p
        psi = np.sum(cp*d, axis=1)
        grad = np.stack((np.sum((c@pz)*d, axis=1)+psi/(2*z),
                         np.sum(((c*(1j*self.k))@p)*d, axis=1),
                         np.sum(cp*d*(1j*self.q), axis=1)))
        return np.sqrt(z)*psi.real, np.sqrt(z)*grad.real

    def stress(self, z, x, y):
        field, gradient = self.legs(z, x, y)
        tensor = np.einsum('abn,n->ab', stress_from_jet(z, field, gradient), self.weights)
        return tensor, float(-np.sqrt(2)*np.sum(self.weights*field*field))
