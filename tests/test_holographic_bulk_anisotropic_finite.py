import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_anisotropic_finite as finite


class AnisotropicFiniteTests(unittest.TestCase):
    def test_radial_angular_stabilization(self):
        for r in (.1, 1., 10., 100.):
            for cutoff in (.01, .001):
                self.assertAlmostEqual(finite.radial_angular(r, 1., 3., cutoff),
                    finite.radial_angular(r, 1., 3., cutoff, stable=False), delta=1e-11)

    def test_zero_radial_cutoff(self):
        for r in (.1, 1., 10., 100.):
            self.assertAlmostEqual(finite.radial_angular(r, 1., 3., 0.),
                                  finite.original.angular(r, 1., 3.), delta=1e-12)

    def test_incomplete_laplace_integral(self):
        for q in (1., 3., 10.):
            cutoff = .03
            direct = quad(lambda s: s*np.exp(-q*s), cutoff, np.inf, epsabs=1e-12)[0]
            expected = np.exp(-q*cutoff)*(1+q*cutoff)/(q*q)
            self.assertAlmostEqual(direct, expected, delta=1e-11)

    def test_zero_momentum(self):
        self.assertEqual(finite.radial_angular(1., 0., 3., .01), 0.)


if __name__ == '__main__':
    unittest.main()
