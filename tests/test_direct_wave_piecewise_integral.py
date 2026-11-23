from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_piecewise_integral import PiecewiseIn, angular_for


class PiecewiseRadialTest(unittest.TestCase):
    def test_join_location_invariance(self):
        radii = np.array([1.85, 1.95, 2.2, 3.5])
        for omega in (-.5, .5, .7):
            lam = angular_for(omega)['lam']
            a = PiecewiseIn(omega, lam, 1.9).evaluate(radii)
            b = PiecewiseIn(omega, lam, 2.).evaluate(radii)
            np.testing.assert_allclose(a, b, rtol=1e-10, atol=1e-13)

    def test_domain_rejection(self):
        radial = PiecewiseIn(.5, angular_for(.5)['lam'])
        for r in ([1.7], [3.7]):
            with self.assertRaises(ValueError):
                radial.evaluate(r)


if __name__ == '__main__':
    unittest.main()
