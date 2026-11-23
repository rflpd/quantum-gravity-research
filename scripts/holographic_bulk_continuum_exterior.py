"""Nonperiodic compact-normal scalar legs and stress outside the radial collar."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_heat_realspace import unsmoothed_jet, gaussian_nodes, stress_from_jet
from holographic_bulk_heat_preparation import cap_filter, GAP
from holographic_bulk_metric import source_grid


def cap_quadrature(by, signs, ell=.16, order=16, cutoff=10.):
    """Gaussian y integral split at both cap joins, with explicit tail cutoff."""
    by, signs = np.asarray(by), np.asarray(signs)
    joins = np.sort(np.stack(((signs*GAP-by)/ell, (signs*GAP/2-by)/ell)), axis=0)
    joins = np.clip(joins, -cutoff, cutoff)
    # Resolve the Gaussian itself even when the cap joins lie outside its mass.
    edges = np.sort(np.stack((np.full_like(by, -cutoff), np.full_like(by, -cutoff/2),
                              np.zeros_like(by), joins[0], joins[1],
                              np.full_like(by, cutoff/2), np.full_like(by, cutoff))), axis=0)
    nodes, weights = leggauss(order)
    positions, measures = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        u = lo[:, None]+(hi-lo)[:, None]*(nodes+1)/2
        y = by[:, None]+ell*u
        mask = np.stack([cap_filter(row, int(sign)) for row, sign in zip(y, signs)])
        measure = (hi-lo)[:, None]*weights/2*np.exp(-u*u/2)/np.sqrt(2*np.pi)*mask
        positions.append(y)
        measures.append(measure)
    return np.concatenate(positions, axis=1), np.concatenate(measures, axis=1)


class ContinuumExterior:
    def __init__(self, source=16, xorder=12, yorder=16, radial_order=16):
        self.ell = .16
        self.weight = CollarWeight(.04, .4, radial_order)
        bx, by, w = source_grid(source, 2*source)
        self.bx = np.tile(bx, 2)
        self.by = np.concatenate((by, -by))
        self.weights = np.tile(w, 2)
        self.signs = np.repeat([-1, 1], len(by))
        self.xnodes, self.xweights = gaussian_nodes(xorder)
        self.ynodes, self.yweights = cap_quadrature(self.by, self.signs, self.ell, yorder)

    def legs(self, z, x, y):
        if z <= self.weight.radius:
            raise ValueError('Exterior image formula requires z > R.')
        field = np.zeros_like(self.bx)
        gradient = np.zeros((3, len(self.bx)))
        dy = y-self.ynodes
        # The two radial images have equal weight; no periodic image is added.
        for r, rw in zip(self.weight.z, self.weight.measure*self.weight.base(self.weight.z)[0]):
            for shift, xw in zip(self.xnodes, self.xweights):
                dx = np.broadcast_to((x-self.bx-self.ell*shift)[:, None], dy.shape)
                for wall in (r, -r):
                    value, derivative = unsmoothed_jet(z, dx, dy, wall)
                    factor = rw*xw/2
                    field += factor*np.sum(self.yweights*value, axis=1)
                    gradient += factor*np.sum(self.yweights[None, :, :]*derivative, axis=2)
        return field, gradient

    def stress(self, z, x, y):
        field, gradient = self.legs(z, x, y)
        tensor = np.einsum('abn,n->ab', stress_from_jet(z, field, gradient), self.weights)
        square = -np.sqrt(2)*np.sum(self.weights*field*field)
        return tensor, float(square)

    def axis_asymptote(self):
        masses = np.sum(self.yweights, axis=1)
        coefficient = np.sum(self.weights*masses*masses)/(2*np.pi)
        return -np.sqrt(2)*coefficient*np.diag([1.5, -.75, -.75])
