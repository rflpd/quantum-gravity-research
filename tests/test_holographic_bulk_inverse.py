import sys
import unittest
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_inverse as inverse


class InverseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with mp.workdps(60):
            cls.ode = inverse.ode_controls()
            cls.propagator = inverse.propagator_controls()
            cls.literal = inverse.ode_controls(literal_g2=True)
            cls.scalar = inverse.scalar_controls()
            cls.projector = inverse.projector_scalar_controls()

    def test_primary_receipts(self):
        for path, digest in inverse.RECEIPTS.items():
            self.assertEqual(inverse.sha(inverse.ROOT/path), digest)

    def test_scalar_ode_for_graviton(self):
        self.assertTrue(all(r['ode_error'] < 1e-40 for r in self.ode))

    def test_tensor_trace(self):
        self.assertTrue(all(r['trace_error'] < 1e-40 for r in self.ode))

    def test_tensor_transverse(self):
        self.assertTrue(all(r['transverse_error'] < 1e-40 for r in self.ode))

    def test_tensor_reconstruction(self):
        self.assertTrue(all(r['reconstruction_error'] < 1e-40 for r in self.ode))

    def test_literal_formula_failure_retained(self):
        self.assertTrue(all(r['trace_error'] > .1 for r in self.literal))

    def test_radial_boundary_coefficient(self):
        self.assertTrue(all(r['cutoffs'][-1]['relative_error'] < 1e-3 for r in self.propagator))

    def test_radial_convergence(self):
        for row in self.propagator:
            errors = [r['relative_error'] for r in row['cutoffs']]
            self.assertTrue(all(a > b for a, b in zip(errors, errors[1:])))

    def test_precision(self):
        self.assertTrue(all(r['precision_error'] < 1e-25 for r in self.propagator))

    def test_required_scalar_projector(self):
        self.assertTrue(all(r['omitted_scalar_relative_error'] > .1 for r in self.propagator))
        self.assertTrue(all(r['relative_error'] < 1e-40 for r in self.projector))

    def test_mixed_leg_decay(self):
        for row in self.propagator:
            self.assertLess(row['cutoffs'][-1]['mixed_leg_norm'],
                            row['cutoffs'][-2]['mixed_leg_norm']/2)

    def test_fourier_scalar_equation(self):
        self.assertTrue(all(r['equation_error'] < 1e-40 for r in self.scalar))

    def test_fourier_tensor_components(self):
        self.assertTrue(all(max(r['derivative_error'], r['component_error']) < 1e-40
                            for r in self.scalar))

    def test_norm_boundary(self):
        with mp.workdps(40):
            k, lower, upper = mp.mpf(1), mp.mpf('.2'), mp.mpf('.4')
            direct = mp.quad(lambda z: inverse.norm_integrand(z, k), [lower, upper])
            boundary = inverse.norm_boundary(lower, k)-inverse.norm_boundary(upper, k)
            self.assertLess(abs(direct/boundary-1), mp.mpf('1e-25'))

    def test_logarithmic_non_L2_norm(self):
        with mp.workdps(40):
            z, k = mp.mpf('1e-5'), mp.mpf(2)
            coefficient = mp.pi**2*k**4/8
            self.assertLess(abs(z*inverse.norm_integrand(z, k)/coefficient-1), mp.mpf('1e-6'))

    def test_invalid_domains(self):
        for value in ('0', '-1', 'nan', 'inf'):
            with self.assertRaises(ValueError):
                inverse.fourier_data(value, 1)
        for value in ('1', '0', '-1', 'nan'):
            with self.assertRaises(ValueError):
                inverse.g_derivatives(value)
        with self.assertRaises(ValueError):
            inverse.kernel_radial_leg((1, 0, 0), 1)


if __name__ == '__main__':
    unittest.main()
