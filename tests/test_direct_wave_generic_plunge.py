from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_generic_plunge import geometry, rhs, setup, trajectory


class GenericPlungeTest(unittest.TestCase):
    def test_regular_release(self):
        c = setup(.7)
        at_release = rhs(0., None, c)
        self.assertTrue(np.all(np.isfinite(at_release)))
        self.assertTrue(np.all(at_release > 0))
        np.testing.assert_allclose(rhs(1e-6, None, c), at_release, rtol=1e-8)
        r, gap, _ = geometry(0., c)
        self.assertAlmostEqual(r, c['rt'], places=14)
        self.assertAlmostEqual(gap, c['rt']-c['rp'], places=14)

    def test_explicit_gap_and_horizon_rates(self):
        c = setup(.7)
        end, result = trajectory(c)
        r, gap, rstar = geometry(end, c)
        self.assertEqual(r, c['rp'])
        self.assertGreater(gap, 0)
        self.assertAlmostEqual(rstar, -110, places=9)
        dt, dphi, _ = rhs(end, None, c)
        self.assertAlmostEqual(dphi/dt, c['omega_h'], places=12)
        drstar = -2*end*(r*r+c['spin']**2)/(r-(2-c['rp']))
        self.assertLess(abs(dt/(-drstar)-1), 1e-11)
        self.assertTrue(np.all(np.isfinite(result.y)))


if __name__ == '__main__':
    unittest.main()
