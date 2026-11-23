"""Nonzero-mode 2D boundary algebra; inputs must come from the physical state."""
import numpy as np

from holographic_bulk_metric import source_grid


def frame(q):
    q = np.asarray(q, dtype=float)
    if q.shape != (2,) or not np.all(np.isfinite(q)) or np.linalg.norm(q) == 0:
        raise ValueError('A finite nonzero two-dimensional wavevector is required')
    k = np.linalg.norm(q)
    n = q/k
    return k, n, np.array([-n[1], n[0]])


def metric_split(h, q):
    k, n, _ = frame(q)
    h = np.asarray(h, dtype=complex)
    if h.shape != (2, 2) or not np.allclose(h, h.T):
        raise ValueError('Symmetric two-dimensional metric perturbation required')
    longitudinal = n@h@n
    sigma = (np.trace(h)-longitudinal)/2
    v = (h@n-n*(longitudinal/2+sigma))/(1j*k)
    return sigma, v


def reconstruct(trace, divergence, q):
    k, n, m = frame(q)
    divergence = np.asarray(divergence, dtype=complex)
    if divergence.shape != (2,):
        raise ValueError('Two-dimensional divergence required')
    longitudinal = n@divergence/(1j*k)
    mixed = m@divergence/(1j*k)
    return ((trace-longitudinal)*np.outer(m, m)
            + longitudinal*np.outer(n, n)
            + mixed*(np.outer(n, m)+np.outer(m, n)))


def source_transform(order, q):
    """Both reflected caps, retaining the actual x-center phases."""
    x, y, weights = source_grid(order, 2*order)
    q = np.asarray(q, dtype=float)
    if q.shape != (2,) or not np.all(np.isfinite(q)):
        raise ValueError('Finite two-dimensional wavevector required')
    return 2*np.sum(weights*np.exp(-1j*q[0]*x)*np.cos(q[1]*np.abs(y)))
