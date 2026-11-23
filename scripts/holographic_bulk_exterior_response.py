"""Finite-geodesic-ball exterior TT response, not a full metric or entropy."""
import numpy as np

from holographic_bulk_euclidean_kernel_fast import contract
from holographic_bulk_exterior_geodesic import exterior_nodes


def integrate_exterior(calc, point, distance=3., radial_order=4,
                       angular_order=8, azimuth=16):
    """Integrate scalar stress at z>R; calc supplies covariant stress and R.

    Nodes carry invariant dvol. The lower-index kernel therefore needs z^4
    to raise both source stress indices, unlike the coordinate-plane runner.
    The local conformal response and the collar response are NOT included.
    """
    radius = float(calc.weight.radius)
    if not np.isfinite(radius) or radius <= 0:
        raise ValueError('Require a finite positive source collar radius.')
    point = np.asarray(point, dtype=float)
    if point.shape != (3,) or not np.all(np.isfinite(point)):
        raise ValueError('Require one finite three-coordinate observation.')
    if not np.isfinite(distance) or distance <= 0:
        raise ValueError('Require a finite positive geodesic cutoff.')
    for order in (radial_order, angular_order, azimuth):
        if isinstance(order, bool) or not isinstance(order, (int, np.integer)) or order <= 0:
            raise ValueError('Quadrature orders must be positive integers.')
    sources, volumes = exterior_nodes(point, radius=radius, distance=distance,
                                     radial_order=radial_order,
                                     angular_order=angular_order, azimuth=azimuth)
    if (not np.all(np.isfinite(sources)) or not np.all(np.isfinite(volumes))
            or np.any(sources[:, 0] <= radius) or np.any(volumes <= 0)):
        raise ValueError('Invalid exterior nodes or invariant volume weights.')
    tensors = []
    for source in sources:
        tensor, _ = calc.stress(*source)
        tensor = np.asarray(tensor, dtype=float)
        if tensor.shape != (3, 3) or not np.all(np.isfinite(tensor)):
            raise ValueError('Nonfinite or malformed exterior stress.')
        if not np.allclose(tensor, tensor.T, rtol=1e-12, atol=0):
            raise ValueError('Exterior stress must be symmetric.')
        tensors.append(tensor)
    terms = (16*np.pi*volumes*sources[:, 0]**4)[:, None, None]*contract(
        point, sources, np.asarray(tensors))
    if not np.all(np.isfinite(terms)):
        raise ValueError('Nonfinite exterior response.')
    total = np.sum(terms, axis=0)
    return dict(point=point.tolist(), hTT_over_G=total.tolist(),
                tensor_absolute_integral=float(np.linalg.norm(terms, axis=(1, 2)).sum()),
                nodes=len(sources), radius=radius, distance=distance,
                quadrature=dict(radial=radial_order, angular=angular_order, azimuth=azimuth),
                scope='Scalar exterior z>R inside a finite observer-centered ball only. '
                      'No exterior tail, collar, local conformal term, entropy or error bound.')
