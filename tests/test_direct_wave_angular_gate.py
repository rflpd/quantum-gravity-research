from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_angular_gate import basis, solve
from direct_wave_plunge import constants
from direct_wave_source_operator import coefficients


class AngularGateTest(unittest.TestCase):
    def test_spherical_limit(self):
        sol = solve(0)
        self.assertEqual(sol['A'], 4)
        x = np.linspace(-1, 1, 100)
        y = sol['vector']@basis(x, 18)[0]
        np.testing.assert_allclose(y, np.sqrt(5/2)*(1+x)**2/4, atol=1e-14)

    def test_equatorial_theta_derivative(self):
        sol = solve(.35)
        eps = 1e-5
        theta = np.pi/2+np.array([-eps, eps])
        y = sol['vector']@basis(np.cos(theta), 18)[0]
        self.assertLess(abs((y[1]-y[0])/(2*eps)-sol['s1']), 1e-9)

    def test_physical_angular_source_cutoff(self):
        orbit = constants(.7)
        values = []
        for cutoff in (18, 24):
            sol = solve(.35, cutoff)
            values.append(coefficients(2.2, .7, orbit['energy'], orbit['angular'],
                                       .5, 2, sol['lam'], sol['s0'], sol['s1']))
        for key in values[0]:
            self.assertLess(abs(values[0][key]-values[1][key]), 1e-12)

    def test_scope_rejection(self):
        for value in (1j, 1.81, float('nan')):
            with self.assertRaises(ValueError):
                solve(value)


if __name__ == '__main__':
    unittest.main()
