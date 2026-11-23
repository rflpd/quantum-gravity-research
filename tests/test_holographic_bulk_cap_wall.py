import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_wall as subject
from holographic_bulk_heat_wall import closed_moments


class CapWallTests(unittest.TestCase):
    def test_filter_derivative(self):
        y = np.linspace(-.95*subject.GAP, -.55*subject.GAP, 19)
        step = 1e-6
        finite = (subject.cap_filter(y+step)-subject.cap_filter(y-step))/(2*step)
        np.testing.assert_allclose(subject.filter_derivative(y), finite, rtol=2e-6, atol=1e-8)

    def test_gaussian_spectral_formula(self):
        wall, ell = .04, .16
        a0 = 1/(4*np.pi*ell**2)
        a1 = 1/(8*np.sqrt(np.pi)*ell**3)
        normal, moment = subject.spectral_moments(a0, a1, np.eye(2)*a1/2, wall)
        expected = closed_moments(wall, ell)
        np.testing.assert_allclose(normal, expected[0], rtol=1e-14)
        np.testing.assert_allclose(moment, np.eye(2)*expected[1], rtol=1e-14)

    def test_anisotropic_constraint_trace(self):
        normal, moment = subject.spectral_moments(3., 20., np.diag([8., 12.]), .04)
        tau = -16*np.pi*.04*normal
        pzero = 16*np.pi*(np.trace(moment)*np.eye(2)-moment)
        self.assertAlmostEqual(np.trace(pzero)/tau, 1., places=14)
        np.testing.assert_allclose(pzero-tau*np.eye(2), -16*np.pi*moment, rtol=1e-14)


if __name__ == '__main__':
    unittest.main()
