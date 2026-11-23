"""Source-centered initial-face coordinate and gradient controls."""

import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_compact_polar as polar


class PolarTests(unittest.TestCase):
    def test_cutoff_endpoints(self):
        for radius in (4., 8., 32.):
            for sigma in (.7, 1., 1.3):
                for b in (1.7, 2., 2.3):
                    alpha, beta = np.arcsin(1/radius), np.arcsin(b/(sigma*radius))
                    for theta in (alpha+beta, np.pi+alpha-beta):
                        z, x = sigma*np.sin(theta), b+sigma*np.cos(theta)
                        self.assertAlmostEqual(np.hypot(x, z)/z, radius, places=11)

    def test_initial_jacobian(self):
        z, x, step = .8, 1.9, 1e-6
        coordinate = lambda z, x: np.array([np.hypot(x, z)/z, np.log(np.hypot(x, z))])
        dz = (coordinate(z+step, x)-coordinate(z-step, x))/(2*step)
        dx = (coordinate(z, x+step)-coordinate(z, x-step))/(2*step)
        actual = coordinate(z, x)[0]*abs(np.linalg.det(np.stack((dz, dx), axis=-1)))
        self.assertAlmostEqual(actual/(x/z**3), 1., places=8)

    def test_domain_and_orientation(self):
        points, weights, sigma, b, z, x = polar.polar_nodes(8., 12, 12)
        self.assertTrue(np.all((points[:, 1] > 1.25) & (points[:, 1] < 8.)))
        self.assertTrue(np.all((points[:, 2] > -1) & (points[:, 2] < 1.4)))
        self.assertTrue(np.all(weights <= 0))
        np.testing.assert_allclose(np.sqrt(z*z+(x-b)**2), sigma, rtol=2e-15)
        plane = polar.pair.plane_coordinates(points.T)[0]
        np.testing.assert_allclose(plane[1], z, rtol=1e-14)
        np.testing.assert_allclose(plane[2], x, rtol=1e-14)

    def test_per_source_gradient(self):
        b = 2.
        point = np.array([0., .83, 1.7])
        def value(p):
            t, z, x = p
            radius = np.hypot(z, x-b)
            j = polar.pair.bump_jet(t+radius, 1., .3)
            return -np.pi*z**3/8*(j[2]/radius**3-3*j[1]/radius**4+3*j[0]/radius**5)
        step = 1e-6
        expected = [(value(point+step*d)-value(point-step*d))/(2*step) for d in np.eye(3)]
        actual = polar.per_source_gradient(np.hypot(point[1], point[2]-b), b, point[1], point[2])
        np.testing.assert_allclose(actual, expected, rtol=1e-7, atol=1e-8)

    def test_unsupported_cutoff(self):
        with self.assertRaises(ValueError):
            polar.polar_nodes(2., 8, 8)


if __name__ == '__main__':
    unittest.main()
