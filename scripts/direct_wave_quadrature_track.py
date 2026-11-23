"""Direct quadrature of the state-independent plunge trajectory derivatives."""
import numpy as np
from scipy.special import roots_legendre


class QuadratureTrack:
    def __init__(self, c, endpoint, step=.01, order=16):
        self.c = c
        self.edges = np.linspace(0, endpoint, int(np.ceil(endpoint/step))+1,
                                 dtype=np.longdouble)
        nodes, weights = roots_legendre(order)
        self.nodes, self.weights = nodes.astype(np.longdouble), weights.astype(np.longdouble)
        parts = self.integrate(self.edges[:-1], self.edges[1:])
        self.prefix = np.concatenate([np.zeros((3, 1), dtype=np.longdouble),
                                      np.cumsum(parts, axis=1)], axis=1)

    def rates(self, y):
        c = self.c
        a, e, l, rp, distance = [np.longdouble(c[k]) for k in
                                ('spin', 'energy', 'angular', 'rp', 'distance')]
        gap = distance*np.exp(-y*y)
        r = rp+gap
        b = l-a*e
        p = e*(r*r+a*a)-a*l
        q = np.polyval(np.asarray(c['quotient'], dtype=np.longdouble), r)
        ratio = np.ones_like(y)
        np.divide(np.sqrt(-np.expm1(-y*y)), y, out=ratio, where=y != 0)
        prefactor = 2/(np.sqrt(-r*distance*q)*ratio)
        outer = r-(2-rp)
        return prefactor*np.array([gap*a*b+(r*r+a*a)*p/outer,
                                   gap*b+a*p/outer, gap*r*r])

    def integrate(self, left, right):
        half = (right-left)/2
        nodes = (right+left)[..., None]/2+half[..., None]*self.nodes
        return half*np.sum(self.rates(nodes)*self.weights, axis=-1)

    def sol(self, y):
        y = np.asarray(y, dtype=np.longdouble)
        if np.any(y < 0) or np.any(y > self.edges[-1]):
            raise ValueError('Outside trajectory quadrature interval')
        index = np.minimum(np.searchsorted(self.edges, y, side='right')-1,
                           len(self.edges)-2)
        return np.asarray(self.prefix[:, index]+self.integrate(self.edges[index], y), dtype=float)
