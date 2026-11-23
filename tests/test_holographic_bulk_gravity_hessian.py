import sys
import unittest
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_gravity_hessian as gravity


class GravityHessianTests(unittest.TestCase):
    def test_independent_curvature_identities(self):
        self.assertTrue(all(gravity.symbolic_checks().values()))

    def test_upper_endpoint_fixed(self):
        for name in ('trace', 'tracefree', 'boundary_value'):
            for index in range(4):
                self.assertEqual(gravity.profiles(name, mp.mpf(1))[index], 0)
                self.assertAlmostEqual(float(mp.diff(lambda z: gravity.profiles(name, z)[index], 1)),
                                       0., delta=1e-25)

    def test_unperturbed_action(self):
        with mp.workdps(40):
            # A fixed upper-wall constant remains; it has zero variation.
            self.assertLess(abs(gravity.action('trace', 0, 0)-1/(8*mp.pi)), mp.mpf('1e-35'))

    def test_unknown_profile_rejected(self):
        with self.assertRaises(ValueError):
            gravity.profiles('unknown', mp.mpf('.5'))


if __name__ == '__main__':
    unittest.main()
