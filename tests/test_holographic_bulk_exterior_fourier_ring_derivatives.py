"""Independent differential checks, outside the frozen control manifest."""
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing


def test_coordinate_gradient_by_finite_difference():
    calc = ExteriorFourierRing(source=2, order=8, cutoff=64., radial_order=12)
    point = np.array([.6, .3, .4])
    _, gradient = calc.legs(*point)
    errors = []
    for step in (2e-4, 1e-4):
        derivatives = []
        for axis in range(3):
            delta = np.eye(3)[axis]*step
            upper = calc.legs(*(point+delta))[0]
            lower = calc.legs(*(point-delta))[0]
            derivatives.append((upper-lower)/(2*step))
        errors.append(np.linalg.norm(np.array(derivatives)-gradient)/np.linalg.norm(gradient))
    assert errors[1] < errors[0]/3
    assert errors[1] < 1e-7


def test_exterior_klein_gordon_equation_by_differentiated_jets():
    calc = ExteriorFourierRing(source=2, order=8, cutoff=64., radial_order=12)
    point = np.array([.6, .3, .4])
    field, gradient = calc.legs(*point)
    step = 1e-5
    laplacian = np.zeros_like(field)
    for axis in range(3):
        delta = np.eye(3)[axis]*step
        upper = calc.legs(*(point+delta))[1][axis]
        lower = calc.legs(*(point-delta))[1][axis]
        laplacian += (upper-lower)/(2*step)
    # H3 scalar Box = z^2 Delta_E - z*d_z, for m^2=-3/4.
    terms = [point[0]**2*laplacian, -point[0]*gradient[0], .75*field]
    residual = np.linalg.norm(sum(terms))/sum(np.linalg.norm(v) for v in terms)
    assert residual < 1e-7
