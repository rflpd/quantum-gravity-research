from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing, NORMAL
from holographic_bulk_continuum_exterior import ContinuumExterior


def complex_jets(calc, z, point):
    momentum = np.hypot(calc.k[:, None], calc.q[None, :])
    p = np.zeros_like(momentum)
    for r, w in zip(calc.weight.z, calc.weight.measure*calc.weight.base(calc.weight.z)[0]):
        p += NORMAL*w/2*(np.exp(-momentum*(z-r))+np.exp(-momentum*(z+r)))
    c = np.exp(-.5*.16**2*calc.k**2+1j*(point[0]-calc.bx[:, None])*calc.k)*calc.wk/(2*np.pi)
    d = calc.fy*np.exp(1j*calc.q*point[1])*calc.wq/(2*np.pi)
    psi = np.sum((c@p)*d, axis=1)
    gradient = np.stack((np.sum((c@(-momentum*p))*d, axis=1)+psi/(2*z),
                         np.sum(((c*(1j*calc.k))@p)*d, axis=1),
                         np.sum((c@p)*d*(1j*calc.q), axis=1)))
    return np.sqrt(z)*psi.real, np.sqrt(z)*gradient.real


def test_positive_quadrant_pairing_matches_complex_transform():
    calc = ExteriorFourierRing(source=2, order=6, cutoff=32., radial_order=12)
    points = np.array([[.2, -.3], [.5, .6], [-.2, .1]])
    rows = list(calc.jets(.7, points, batch=3))
    fields = np.concatenate([r[1] for r in rows], axis=0)
    gradients = np.concatenate([r[2] for r in rows], axis=1)
    for index, point in enumerate(points):
        field, grad = complex_jets(calc, .7, point)
        np.testing.assert_allclose(fields[:, index], field, atol=1e-14, rtol=1e-12)
        np.testing.assert_allclose(gradients[:, :, index], grad, atol=1e-14, rtol=1e-12)


@pytest.mark.parametrize('z,xorder,yorder', [(.401, 64, 80), (.8, 20, 28), (2., 20, 28)])
def test_fourier_against_direct_image_stress(z, xorder, yorder):
    calc = ExteriorFourierRing(source=2, order=16, cutoff=128.)
    image = ContinuumExterior(source=2, xorder=xorder, yorder=yorder, radial_order=36)
    points = np.array([[.3, .4], [-.2, -.7]])
    tensor, square = calc.stress_points(z, points)
    reference = [image.stress(z, *point) for point in points]
    expected_tensor = np.array([v[0] for v in reference])
    expected_square = np.array([v[1] for v in reference])
    assert np.linalg.norm(tensor-expected_tensor)/np.linalg.norm(expected_tensor) < 1e-4
    assert np.linalg.norm(square-expected_square)/np.linalg.norm(expected_square) < 1e-4


def test_batch_reflection_and_radial_normalization():
    calc = ExteriorFourierRing(source=2, order=8, cutoff=64., radial_order=12)
    tensor, square = calc.stress_points(.6, [[.3, .4], [.3, -.4]], batch=1)
    other = calc.stress_points(.6, [[.3, .4], [.3, -.4]], batch=7)
    np.testing.assert_allclose(tensor, other[0], rtol=1e-12, atol=1e-14)
    np.testing.assert_allclose(square, other[1], rtol=1e-12, atol=1e-14)
    reflection = np.diag([1., 1., -1.])
    np.testing.assert_allclose(tensor[1], reflection@tensor[0]@reflection, rtol=1e-12, atol=1e-14)
    assert calc.weight.normalization == ExteriorFourierRing(source=2).weight.normalization
    with pytest.raises(ValueError, match='z>R'):
        calc.stress_points(.4, [[0., 0.]])
    with pytest.raises(ValueError, match='paired'):
        calc.stress_points(.6, [[np.nan, 0.]])


def test_single_point_methods_use_exterior_images():
    calc = ExteriorFourierRing(source=2, order=8, cutoff=64., radial_order=4)
    tensor, square = calc.stress_points(.6, [[.3, .4]])
    single, scalar = calc.stress(.6, .3, .4)
    np.testing.assert_array_equal(tensor[0], single)
    assert square[0] == scalar
    field, gradient = calc.legs(.6, .3, .4)
    expected = complex_jets(calc, .6, (.3, .4))
    np.testing.assert_allclose(field, expected[0], rtol=1e-12, atol=1e-14)
    np.testing.assert_allclose(gradient, expected[1], rtol=1e-12, atol=1e-14)
    with pytest.raises(ValueError, match='z>R'):
        calc.stress(.4, 0., 0.)
