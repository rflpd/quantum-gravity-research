import unittest

import numpy as np

from scripts.direct_wave_plunge import constants, motion


class PlungeTests(unittest.TestCase):
    def test_schwarzschild_isco(self):
        c = constants(0)
        self.assertAlmostEqual(c['ri'], 6)
        self.assertAlmostEqual(c['energy'], np.sqrt(8/9))
        self.assertAlmostEqual(c['angular'], np.sqrt(12))

    def test_conserved_quantities_and_radial_potential(self):
        c = constants(.672509)
        a, e, l = c['spin'], c['energy'], c['angular']
        r = np.linspace(c['rp']+.01, c['ri']-.05, 100)
        m = motion(r, c)
        gtt, gtp = -(1-2/r), -2*a/r
        gpp = r*r+a*a+2*a*a/r
        np.testing.assert_allclose(-(gtt*m['tdot']+gtp*m['phidot']), e, atol=1e-12)
        np.testing.assert_allclose(gtp*m['tdot']+gpp*m['phidot'], l, atol=1e-12)
        delta = r*r-2*r+a*a
        potential = (e*(r*r+a*a)-a*l)**2-delta*(r*r+(l-a*e)**2)
        np.testing.assert_allclose(m['rdot']**2, potential/r**4, rtol=1e-7, atol=1e-14)
        self.assertTrue(np.all(m['udot'] > m['tdot']))

    def test_horizon_limit(self):
        c = constants(.672509)
        m = motion(c['rp']+1e-7, c)
        self.assertAlmostEqual(m['beta'], 1, places=5)
        self.assertAlmostEqual(m['omega'].real, 2*c['omega_h'], places=6)
        self.assertAlmostEqual(-m['omega'].imag, c['kappa'], places=6)


if __name__ == '__main__':
    unittest.main()
