from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_generic_plunge import setup, rhs
from direct_wave_quadrature_track import QuadratureTrack


class QuadratureTrackTest(unittest.TestCase):
    def test_rates_and_initial_value(self):
        c = setup(.7)
        track = QuadratureTrack(c, 6.)
        y = np.array([0., .001, .1, 1., 5.], dtype=np.longdouble)
        ref = np.array([rhs(float(x), None, c) for x in y]).T
        np.testing.assert_allclose(track.rates(y), ref, rtol=2e-12, atol=1e-12)
        np.testing.assert_array_equal(track.sol(0.), np.zeros(3))
        self.assertEqual(track.sol(y).shape, (3, 5))
        with self.assertRaises(ValueError):
            track.sol(7.)

    def test_refinement(self):
        c = setup(.7)
        a = QuadratureTrack(c, 6., .01, 16)
        b = QuadratureTrack(c, 6., .005, 32)
        y = np.linspace(0, 6, 401)
        np.testing.assert_allclose(a.sol(y), b.sol(y), rtol=1e-13, atol=1e-12)


if __name__ == '__main__':
    unittest.main()
