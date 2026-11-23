import sys
from pathlib import Path
import mpmath as mp
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_euclidean_kernel import coefficients, contract
from holographic_bulk_inverse import tensor_coefficients, kernel_radial_leg


def test_coefficients_against_hypergeometric_reference():
    xs = np.array([1.000001, 1.005, 1.01, 1.1, 2., 10., 100., 1000.])
    with mp.workdps(60):
        expected = np.array([[float(v) for v in tensor_coefficients(mp.mpf(float(x)))] for x in xs])
    actual = coefficients(xs)
    errors = np.linalg.norm(actual-expected, axis=1)/np.linalg.norm(expected, axis=1)
    assert np.max(errors) < 1e-9, errors


def test_full_contraction_matches_all_reference_legs():
    point = (.8, .3, .4)
    source = np.array([[.2, -.1, .12]])
    tensor = np.array([[[.7, .1, -.2], [.1, .4, .3], [-.2, .3, -.5]]])
    relative_point = (point[0], point[1]-source[0, 1], point[2]-source[0, 2])
    with mp.workdps(50):
        expected = mp.zeros(3)
        for i in range(3):
            for j in range(3):
                expected += kernel_radial_leg(relative_point, source[0, 0], leg=(i, j))*tensor[0, i, j]
    expected = np.array(expected.tolist(), float)
    actual = contract(point, source, tensor)[0]
    np.testing.assert_allclose(actual, expected, atol=1e-12, rtol=1e-9)
    assert abs(np.trace(actual)) < 1e-10*np.linalg.norm(actual)
    pure_trace = contract(point, source, np.eye(3)[None]/source[0, 0]**2)[0]
    assert np.linalg.norm(pure_trace) < 1e-10


def test_kernel_reciprocity_and_observation_divergence():
    point = np.array([.8, .3, .4])
    source = np.array([[.2, -.1, .12]])
    a = np.array([[[.2, -.3, .1], [-.3, .5, .2], [.1, .2, -.4]]])
    b = np.array([[[.7, .1, -.2], [.1, .4, .3], [-.2, .3, -.5]]])
    lhs = np.sum(a*contract(point, source, b))
    rhs = np.sum(b*contract(source[0], point[None], a))
    np.testing.assert_allclose(lhs, rhs, atol=1e-12, rtol=1e-10)
    center = contract(point, source, b)[0]
    step = 2e-5
    derivative = np.zeros(3)
    for axis in range(3):
        delta = np.eye(3)[axis]*step
        derivative += (contract(point+delta, source, b)[0, axis]
                       -contract(point-delta, source, b)[0, axis])/(2*step)
    z = point[0]
    divergence = z*z*derivative-z*center[0]
    divergence[0] += z*np.trace(center)
    assert np.linalg.norm(divergence)/np.linalg.norm(center) < 1e-7
