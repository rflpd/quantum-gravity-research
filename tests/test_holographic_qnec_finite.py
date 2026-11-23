from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_qnec_finite as finite


class FiniteQNECTests(unittest.TestCase):
    def test_canonical_hamiltonian(self):
        row = finite.algebra()
        self.assertEqual(row['canonical_residuals'], ['0']*6)
        self.assertEqual(row['hamiltonian_derivative'], '0')

    def test_vacuum_guess_endpoints_and_tangent(self):
        for direction in (-1, 1):
            u = np.linspace(-1, 1, 31)
            states, U = finite.vacuum_guess(u, 2., 1., .02, direction, .001)
            self.assertLess(np.max(abs(finite.norm(states, 0., 8.)-1)), 1e-13)
            np.testing.assert_allclose(states[:3, 0], [1.019, np.log(.001), -1+direction*.02], atol=1e-13)
            np.testing.assert_allclose(states[:3, -1], [.999, np.log(.001), 1.], atol=1e-13)
            plus, _ = finite.vacuum_guess(u+1e-6, 2., 1., .02, direction, .001)
            minus, _ = finite.vacuum_guess(u-1e-6, 2., 1., .02, direction, .001)
            np.testing.assert_allclose((plus-minus)/(2e-6), U*finite.rhs(states, 0., 8.), atol=1e-8)

    def test_vacuum_derivative_regulator(self):
        for direction in (-1, 1):
            exact = finite.exact_static(2., 0., direction, .001, 0.)
            first, second = finite.vacuum_derivatives(2., .001, direction)
            self.assertAlmostEqual(first, exact['first'], places=14)
            self.assertAlmostEqual(second, exact['second'], places=14)

    def test_bvp_against_vacuum_and_btz(self):
        for epsilon in (0., .01):
            for direction in (-1, 1):
                actual = finite.geodesic(2., 1., .001, direction, epsilon, 8., thermal=True)
                exact = finite.exact_static(2., .001, direction, .001, epsilon)
                self.assertEqual(actual['status'], 0)
                self.assertLess(actual['norm_error'], 1e-7)
                self.assertLess(actual['boundary_error'], 1e-8)
                self.assertLess(abs(actual['area']-exact['area']), 1e-7)
                self.assertLess(abs(actual['first']-exact['first']), 1e-7)

    def test_null_displacement_validity(self):
        with self.assertRaises(ValueError):
            finite.vacuum_guess(np.array([0.]), 2., 1., 2., 1, .001)
        with self.assertRaises(ValueError):
            finite.vacuum_guess(np.array([0.]), 2., 1., 0., 0, .001)


if __name__ == '__main__':
    unittest.main()
