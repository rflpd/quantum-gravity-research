import unittest
import numpy as np
from scripts.asymmetric_two_setting import diagnose, spatial_components, direct


class TwoSettingTests(unittest.TestCase):
    def test_checks(self):
        self.assertTrue(diagnose()['passed'])

    def test_independent_holds(self):
        for length in (.08, .10):
            q, r = spatial_components(length)
            for hold in (.3, 7.1):
                self.assertAlmostEqual(q*hold+r, direct(length, hold), places=12)

    def test_mass_scale_and_invalid(self):
        np.testing.assert_allclose(spatial_components(.08, mass_scale=1.01),
                                   1.01*spatial_components(.08), rtol=1e-13)
        for length in (0, -.1, .2, float('nan')):
            with self.assertRaises(ValueError):
                spatial_components(length)
