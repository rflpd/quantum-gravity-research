from pathlib import Path
import sys
import unittest

import mpmath as mp
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_quantum_static as model


class QuantumStaticTests(unittest.TestCase):
    def test_known_coefficients(self):
        with mp.workdps(50):
            for delta, denominator in [('1.5', 280), ('2', 1260), ('2.5', 5544)]:
                self.assertLess(abs(model.coefficient(delta)*denominator-1), mp.mpf('1e-45'))

    def test_replica_residue_is_not_an_interpolation(self):
        n = model.N
        self.assertEqual(sp.expand(model.replica_polynomial(1)-(n*n-1)/3), 0)
        expected = (n*n-1)*(2*n**4+23*n*n+191)/945
        self.assertEqual(sp.expand(model.replica_polynomial(3)-expected), 0)
        for p in (3, 4, 5):
            self.assertEqual(model.replica_polynomial(p).subs(n, 2), 1)
            self.assertEqual(model.replica_polynomial(p).subs(n, 1), 0)

    def test_quadrature_and_tail(self):
        with mp.workdps(50):
            error = abs(model.integral_coefficient('1.5')-model.coefficient('1.5'))
            self.assertLess(error, model.tail_bound('1.5'))

    def test_bulk_propagator_equation_and_normalization(self):
        self.assertEqual(model.propagator_algebra(),
                         dict(radial_equation_residual='0', source_flux='1'))

    def test_kernel_boundary_limit(self):
        with mp.workdps(50):
            for s in (0, 1, 4):
                target = (2*mp.cosh(mp.mpf(s)/2))**-3
                coarse = model.boundary_kernel(s, '1.5', '.01')
                fine = model.boundary_kernel(s, '1.5', '.005')
                self.assertLess(coarse, fine)
                self.assertLess(fine, target)
                self.assertLess(abs(fine/target-1), mp.mpf('2e-5'))

    def test_branch_and_scale(self):
        with mp.workdps(50):
            self.assertEqual(model.interval_case(1, 1, 8), model.interval_case(2, 2, 16))
            self.assertTrue(model.interval_case(1, 1, 8)['disconnected'])
            self.assertFalse(model.interval_case(1, 1, '2.1')['disconnected'])
            case = model.interval_case(1, 2, 10)
            self.assertAlmostEqual(float(case['x']), 8/99)

    def test_invalid_model_parameters(self):
        for delta in ('1', '.5', 'nan', 'inf'):
            with self.assertRaises(ValueError):
                model.coefficient(delta)
        with self.assertRaises(ValueError):
            model.green(0, '1.5')
        with self.assertRaises(ValueError):
            model.boundary_kernel(0, '1.5', 0)
        with self.assertRaises(ValueError):
            model.interval_case(1, 1, 2)
        with self.assertRaises(ValueError):
            model.replica_polynomial(3.5)


if __name__ == '__main__':
    unittest.main()
