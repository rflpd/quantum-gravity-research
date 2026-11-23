from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_panel_quadrature import panel_grid


class PanelGridTest(unittest.TestCase):
    def test_polynomial_integrals(self):
        y, weights = panel_grid([0., .2, 1.3, 3.], 3, 8)
        for degree in range(16):
            exact = 3.**(degree+1)/(degree+1)
            actual = np.sum(weights*y**degree)
            self.assertLess(abs(actual/exact-1), 1e-13)

    def test_order_and_positive_weights(self):
        y, weights = panel_grid([0., .2, 1.3, 3.], 3, 8)
        self.assertTrue(np.all(np.diff(y) > 0))
        self.assertTrue(np.all(weights > 0))
        self.assertGreater(y[0], 0)
        self.assertLess(y[-1], 3)


if __name__ == '__main__':
    unittest.main()
