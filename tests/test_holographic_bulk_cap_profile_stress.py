import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_profile_stress as profile


class ProfileStressTests(unittest.TestCase):
    def test_profile_gradient_and_kg(self):
        point = np.array([.4, .2, -.3])
        value, gradient = profile.profile(point)
        step = 1e-4
        laplacian = 0.
        for axis in range(3):
            direction = np.eye(3)[axis]*step
            plus = profile.profile(point+direction)[0]
            minus = profile.profile(point-direction)[0]
            self.assertAlmostEqual((plus-minus)/(2*step), gradient[axis], places=8)
            laplacian += (plus-2*value+minus)/step**2
        residual = point[0]**2*laplacian-point[0]*gradient[0]+.75*value
        self.assertLess(abs(residual), 1e-8)

    def test_leg_join_and_gradient(self):
        sx, sy = np.array([.1]), np.array([-.5])
        point = np.array([.4, .2, 0.])
        value, gradient = profile.conditional_leg(point, sx, sy)
        np.testing.assert_array_equal(value, 0.)
        np.testing.assert_array_equal(gradient[..., :2], 0.)
        self.assertGreater(abs(gradient[0, 2]), .01)
        step = 1e-5
        for axis in range(3):
            direction = np.eye(3)[axis]*step
            plus = profile.conditional_leg(point+direction, sx, sy)[0]
            minus = profile.conditional_leg(point-direction, sx, sy)[0]
            np.testing.assert_allclose((plus-minus)/(2*step), gradient[..., axis], atol=1e-8)

    def test_source_mean_boundary_normalization(self):
        x, y = .2, -.4
        z = 1e-5
        # phi/sqrt(z) vanishes at z=0; odd extension supplies its derivative.
        psi = profile.profile((z, x, y))[0]/np.sqrt(z)
        measured = np.sqrt(2*np.pi)*psi/z
        self.assertAlmostEqual(measured, profile.boundary_mean(x, y), places=9)
