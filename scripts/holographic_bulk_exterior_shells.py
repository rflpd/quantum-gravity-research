"""Disjoint observer-centered exterior shells with explicit radial panels.

The original finite-ball node generator remains frozen for prior reports.
"""
import math

import numpy as np
from numpy.polynomial.legendre import leggauss

from holographic_bulk_radial_source_contraction import grid


def exterior_shell_nodes(point, edges, radius=.4, radial_order=4,
                         angular_order=8, azimuth=16):
    point = np.asarray(point, dtype=float)
    edges = np.asarray(edges, dtype=float)
    if point.shape != (3,) or not np.all(np.isfinite(point)) or not np.isfinite(radius) or not point[0] > radius > 0:
        raise ValueError('Require a finite observation with z>R>0.')
    if (edges.ndim != 1 or len(edges) < 2 or not np.all(np.isfinite(edges))
            or edges[0] < 0 or np.any(np.diff(edges) <= 0)):
        raise ValueError('Require strictly increasing finite nonnegative radial edges.')
    for value in (radial_order, angular_order, azimuth):
        if isinstance(value, bool) or not isinstance(value, (int, np.integer)) or value < 1:
            raise ValueError('Require positive integer quadrature orders.')
    z, x, y = point
    crossing = math.log(z/radius)
    if edges[0] < crossing < edges[-1]:
        edges = np.unique(np.append(edges, crossing))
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
        s = z/den
        lateral = z*sh*np.sqrt(1-mu*mu)/den
        xx = x+lateral[:, None]*np.cos(phi)
        yy = y+lateral[:, None]*np.sin(phi)
        points.append(np.stack((np.broadcast_to(s[:, None], xx.shape), xx, yy), axis=-1).reshape(-1, 3))
        weights.append(np.broadcast_to((dr*sh*sh*wm*2*np.pi/azimuth)[:, None], xx.shape).ravel())
    nodes, measures = np.concatenate(points), np.concatenate(weights)
    if not np.all(np.isfinite(nodes)) or not np.all(np.isfinite(measures)) or np.any(nodes[:, 0] <= radius) or np.any(measures <= 0):
        raise ValueError('Shell mapping lost finite exterior support or positive volume.')
    return nodes, measures
