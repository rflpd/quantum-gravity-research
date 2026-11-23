import sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_source_density import ket_density, both_cap_density
from holographic_bulk_metric import source_grid


def test_analytic_gradient_and_reflection():
    x, y, _ = source_grid(8, 16)
    x, y = x[::7], y[::7]
    J, gx, gy = ket_density(x, y)
    step = 1e-6
    dx = (ket_density(x+step,y)[0]-ket_density(x-step,y)[0])/(2*step)
    dy = (ket_density(x,y+step)[0]-ket_density(x,y-step)[0])/(2*step)
    np.testing.assert_allclose(gx, dx, atol=1e-9)
    np.testing.assert_allclose(gy, dy, atol=1e-9)
    reflected = both_cap_density(x, -y)
    np.testing.assert_allclose(reflected[0], J)
    np.testing.assert_allclose(reflected[2], -gy)


def test_cartesian_mass_against_original_quadrature():
    z, w = leggauss(400)
    x, y = 2*z[:,None], 2*z[None,:]-2.1
    mass = np.sum(4*w[:,None]*w[None,:]*ket_density(x,y)[0])
    expected = np.sum(source_grid(48,96)[2])
    assert abs(mass-expected)/expected < 1e-5


def test_coordinate_poles_and_outside_support():
    J, gx, gy = ket_density([0.,0.,10.], [-1.,1.,10.])
    np.testing.assert_array_equal(J, 0.)
    np.testing.assert_array_equal(gx, 0.)
    np.testing.assert_array_equal(gy, 0.)
