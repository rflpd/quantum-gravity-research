"""Observer-centered H3 quadrature restricted to source z>R, for the exterior."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from holographic_bulk_radial_source_contraction import grid


def exterior_nodes(point, radius=.4, distance=3., radial_order=4, angular_order=8, azimuth=16):
    """Return source points and dvol weights, with the kernel singularity at r=0.

    This is a finite geodesic ball, not an exterior-tail completion. The
    sinh(r)^2 volume factor resolves the radial integrability of G2~1/r.
    """
    z, x, y = point
    if z <= radius or radius <= 0 or distance <= 0:
        raise ValueError('Require observation z>R>0 and positive geodesic cutoff.')
    crossing = np.log(z/radius)
    edges = sorted(set([0., distance]+([crossing] if crossing < distance else [])))
    r, wr = grid(edges, [radial_order]*(len(edges)-1))
    u, wu = leggauss(angular_order)
    phi = 2*np.pi*(np.arange(azimuth)+.5)/azimuth
    points, weights = [], []
    for rr, dr in zip(r, wr):
        sh, ch = np.sinh(rr), np.cosh(rr)
        low = max(-1., (ch-z/radius)/sh)
        mu = low+(u+1)*(1-low)/2
        wm = wu*(1-low)/2
        den = (np.exp(rr)*(1-mu)+np.exp(-rr)*(1+mu))/2
        zs = z/den
        rho = z*sh*np.sqrt(1-mu*mu)/den
        xx = x+rho[:, None]*np.cos(phi)
        yy = y+rho[:, None]*np.sin(phi)
        points.append(np.stack((np.broadcast_to(zs[:, None], xx.shape), xx, yy), axis=-1).reshape(-1, 3))
        weights.append(np.broadcast_to((dr*sh*sh*wm*2*np.pi/azimuth)[:, None], xx.shape).ravel())
    return np.concatenate(points), np.concatenate(weights)
