from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_qnec_jacobi as jacobi


class JacobiQNECTests(unittest.TestCase):
    def test_generated_derivatives(self):
        for row in jacobi.derivative_controls():
            for key in ('jacobian_error', 'forcing_error', 'norm_gradient_error', 'norm_amplitude_error'):
                self.assertLess(row[key], 1e-6)

    def test_vectorized_derivatives(self):
        Y = np.array([[.1, -.2], [-.2, -1.], [0., .3], [.1, -.05], [.7, -.4], [.8, 1.]])
        J, force, gradient, ne = jacobi.derivatives(Y, .01, 8.)
        self.assertEqual(J.shape, (6, 6, 2))
        for i in range(2):
            actual = jacobi.derivatives(Y[:, i], .01, 8.)
            for multi, single in zip((J, force, gradient, ne), actual):
                np.testing.assert_allclose(multi[..., i], single, atol=1e-14)

    def test_static_amplitude_coefficients(self):
        for row in jacobi.thermal_controls():
            for key in ('A1_error', 'A2_error', 'first_error'):
                self.assertLess(row[key], 1e-8)
            self.assertEqual(row['result']['status'], 0)
            self.assertLess(row['result']['norm_error'], 1e-8)
            self.assertLess(row['result']['identity_error'], 1e-8)

    def test_entropy_square_cancellation(self):
        for direction in (-1, 1):
            row = jacobi.prediction(16., direction, thermal=True)
            exact = jacobi.exact_thermal_q2(direction)
            self.assertLess(abs(row['q2']-exact), 1e-5)
            self.assertGreater(abs(row['q2_without_square']-exact), .01)

    def test_time_dependent_amplitude_identity(self):
        row = jacobi.response(0., 1, 64.)
        self.assertEqual(row['status'], 0)
        self.assertLess(row['identity_error'], 1e-8)
        self.assertLess(row['norm_error'], 1e-8)
        self.assertGreater(row['A1'], 0.)


if __name__ == '__main__':
    unittest.main()
