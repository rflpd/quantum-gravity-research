import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_causal_projector as causal


class CausalProjectorTests(unittest.TestCase):
    def test_scalar_equation_and_bank(self):
        self.assertEqual(causal.scalar_functions()[0], '0')
        for row in causal.bank_controls():
            self.assertLess(row['relative_error'], 1e-7)

    def test_independent_tensor_derivatives(self):
        for x, y in (((0, 0), (1, 2)), ((0, 1), (0, 2)), ((2, 2), (1, 1)), ((1, 1), (0, 0))):
            self.assertLess(causal.coordinate_control(x, y)['relative_error'], 1e-10)

    def test_tensor_trace(self):
        geo = causal.geometry((.09, 1.952, .503))
        inverse = 1/geo[-2]
        terms = [causal.tensor_and_face(geo, (i, i))[0] for i in range(3)]
        trace = sum(inverse[i]*terms[i] for i in range(3))
        self.assertLess(np.linalg.norm(trace)/sum(np.linalg.norm(t) for t in terms), 1e-10)

    def test_directed_quadrature(self):
        points, weights = causal.quadrature(4)
        self.assertAlmostEqual(weights.sum(), .06*.04*.02, places=15)
        for axis in range(3):
            low, lw = causal.quadrature(4, axis, 0)
            high, hw = causal.quadrature(4, axis, 1)
            self.assertTrue(np.all(low[:, axis] == causal.BOX[axis][0]))
            self.assertTrue(np.all(high[:, axis] == causal.BOX[axis][1]))
            self.assertAlmostEqual(lw.sum(), -hw.sum(), places=15)


if __name__ == '__main__':
    unittest.main()
