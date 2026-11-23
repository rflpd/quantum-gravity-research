import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from sgwb_rounding_audit import half_last_place, mean_envelope


class RoundingTests(unittest.TestCase):
    def test_decimal_place(self):
        self.assertAlmostEqual(half_last_place('-1.234567e-07')/5e-14, 1.)

    def test_encloses_corner_means(self):
        from itertools import product
        y, s = np.array([-1., 2.]), np.array([2., 3.])
        dy, ds = np.array([.01, .02]), np.array([.02, .03])
        low, high = mean_envelope(y, s, dy, ds)
        for signs in product([-1, 1], repeat=4):
            yy = y + dy*np.array(signs[:2])
            ss = s + ds*np.array(signs[2:])
            mean = np.sum(yy/ss**2)/np.sum(1/ss**2)
            self.assertLessEqual(low, mean)
            self.assertGreaterEqual(high, mean)


if __name__ == '__main__':
    unittest.main()
