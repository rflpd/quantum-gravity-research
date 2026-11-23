"""Post-review radial contact and periodic-image controls."""

import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.special import zeta

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_source import transverse


class WeylContactControls(unittest.TestCase):
    def test_exponential_radial_smear(self):
        # In scaled coordinates the radial sampling density is exp(-s).
        for epsilon_energy in (.02, .2, 1.):
            def outer(s):
                return 2*np.exp(-s)*quad(
                    lambda t: np.exp(-t-epsilon_energy*(s-t)), 0, s,
                    epsabs=1e-11)[0]
            difference = quad(outer, 0, np.inf, epsabs=1e-10)[0]
            total = quad(lambda s: np.exp(-(1+epsilon_energy)*s),
                         0, np.inf, epsabs=1e-11)[0]**2
            self.assertAlmostEqual(difference, 1/(1+epsilon_energy), places=9)
            self.assertAlmostEqual(total, 1/(1+epsilon_energy)**2, places=10)

    def test_unrestricted_cylinder_image_coefficient(self):
        ell = .16
        for length in (16., 32.):
            modes = np.arange(-2048, 2049)*2*np.pi/length
            s, y = transverse(abs(modes), ell)
            power = np.exp(-ell*ell*modes*modes)
            f = np.sum(power*s)/length
            v = np.sum(power*(2*ell*ell*modes*modes*s+2*s-y))/length
            divergence = 1/(8*np.sqrt(np.pi)*ell**3)
            expected = -zeta(3, 1)/(np.pi*length**3)
            self.assertLess(abs((f-divergence)/expected-1), .01)
            response = np.sqrt(2)*np.pi*(v-f-2*divergence)
            self.assertLess(abs(response/(np.sqrt(2)*zeta(3, 1)/length**3)-1), .01)


if __name__ == '__main__':
    unittest.main()
