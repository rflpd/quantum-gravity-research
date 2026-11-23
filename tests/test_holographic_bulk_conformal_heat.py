import sys
import unittest
from pathlib import Path

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_conformal_heat import coefficients, response


class ConformalHeatTests(unittest.TestCase):
    def test_symbolic_curvature_coefficient(self):
        self.assertEqual(coefficients(), [0,-sp.sqrt(sp.pi)/16,sp.sqrt(sp.pi)/256])

    def test_independent_angular_route(self):
        for v in (.15,.6,1.4):
            self.assertAlmostEqual(response(v),response(v,angular=True),places=11)

    def test_local_subtraction_and_zero_mode(self):
        self.assertLess(abs(response(0)),2e-13)
        v = .05
        scaled = (response(v)+np.sqrt(np.pi)*v*v/16)/v**4
        self.assertLess(abs(scaled/(np.sqrt(np.pi)/256)-1),.002)


if __name__ == '__main__':
    unittest.main()
