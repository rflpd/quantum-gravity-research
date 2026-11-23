import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_collar import cap_transform, ContinuumCollar
from holographic_bulk_continuum_exterior import cap_quadrature, ContinuumExterior
from holographic_bulk_heat_preparation import GAP


def test_complex_cap_transform_against_position_quadrature():
    b = np.array([-GAP, -1., -4.])
    q = np.array([0., 3., 40., 160., 320.])
    y, w = cap_quadrature(b, -np.ones(3), order=160)
    expected = np.sum(w[:, :, None]*np.exp(-1j*y[:, :, None]*q), axis=1)
    np.testing.assert_allclose(cap_transform(q, b), expected, atol=2e-11, rtol=0)


def test_continuous_overlap_with_exterior():
    collar = ContinuumCollar(source=2)
    exterior = ContinuumExterior(source=2, xorder=20, yorder=24, radial_order=24)
    for actual, expected in zip(collar.legs(.8, .3, .4), exterior.legs(.8, .3, .4)):
        np.testing.assert_allclose(actual, expected, rtol=2e-5, atol=2e-9)


def test_interior_observation_derivatives():
    calc = ContinuumCollar(source=2)
    point = np.array([.16, .3, .4])
    _, grad = calc.legs(*point)
    step = 2e-6
    for a in range(3):
        delta = np.eye(3)[a]*step
        measured = (calc.legs(*(point+delta))[0]-calc.legs(*(point-delta))[0])/(2*step)
        np.testing.assert_allclose(measured, grad[a], rtol=2e-5, atol=2e-8)
