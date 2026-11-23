from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_quantum_synthesis as synthesis


class QuantumSynthesisTests(unittest.TestCase):
    def test_exact_order_bookkeeping(self):
        symbolic = synthesis.symbolic_controls()
        self.assertTrue(all(v == '0' for k, v in symbolic.items() if k != 'thermal_quartic_coefficient'))

    def test_mixture_powers(self):
        full = synthesis.assemble(1., 3., 2., 1., .2, .01)
        half = synthesis.assemble(.5, 3., 2., 1., .2, .01)
        self.assertAlmostEqual(half['boundary_approximation'], 1.5-.25*.2)
        self.assertAlmostEqual(full['analytic_envelope_evaluation']/half['analytic_envelope_evaluation'], 8.)
        self.assertEqual(half['route_difference'], 0.)

    def test_vacuum_endpoint(self):
        row = synthesis.assemble(0., 3., 2., 1., .2, .01)
        self.assertEqual(row['illustrative_lower'], 0.)
        self.assertEqual(row['illustrative_upper'], 0.)

    def test_invalid_inputs(self):
        for epsilon in (-.1, 1.1, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                synthesis.assemble(epsilon, 3., 2., 1., .2, .01)
        for d2, bound in ((-.2, .01), (.2, -.01), (.2, float('inf'))):
            with self.assertRaises(ValueError):
                synthesis.assemble(.5, 3., 2., 1., d2, bound)
        with self.assertRaises(ValueError):
            synthesis.hierarchy(.5, .7, .02, -.1)

    def test_fixed_G_radius_hierarchy(self):
        large = synthesis.hierarchy(.5, .7, .04, 1e-9)
        small = synthesis.hierarchy(.5, .7, .02, 1e-9/512)
        self.assertAlmostEqual(small['stress_to_scalar_ratio_per_G']/large['stress_to_scalar_ratio_per_G'], 4.)
        self.assertAlmostEqual(large['G_at_scalar_envelope_equality']/small['G_at_scalar_envelope_equality'], 32.)

    def test_centered_crossover(self):
        r = .02
        row = synthesis.hierarchy(0., 0., r, 1e-9)
        self.assertAlmostEqual(row['G_at_leading_scalar_equality'], (32/7)*r*r)

    def test_independent_thermal_expansion(self):
        self.assertTrue(all(60 < ratio < 68 for ratio in synthesis.thermal_control()['sixth_power_ratios']))

    def test_scope_is_not_a_finite_G_certificate(self):
        row = synthesis.assemble(1., 3., 2., 1., .2, .01)
        self.assertFalse(row['rigorous_numeric_interval'])
        self.assertFalse(row['higher_G_enclosed'])
        self.assertFalse(row['independent_full_entropy_calculation'])
        with self.assertRaises(AssertionError):
            synthesis.domain.compare(dict(full_finite_G_entropy_certified=False),
                                     dict(full_finite_G_entropy_certified=True))


if __name__ == '__main__':
    unittest.main()
