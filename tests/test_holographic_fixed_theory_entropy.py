from fractions import Fraction
import json
from pathlib import Path
import sys
import unittest

import mpmath as mp
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_fixed_theory_entropy as entropy


class FixedTheoryEntropyTests(unittest.TestCase):
    def test_exact_coefficients(self):
        c = entropy.coefficients()
        self.assertEqual(c['ADM_G'], Fraction(-9, 4))
        self.assertEqual(c['linear_theta2'], Fraction(-3, 8))
        self.assertEqual(c['linear_theta4'], Fraction(-1, 160))
        self.assertEqual(c['relative_entropy_theta4'], Fraction(1, 40))

    def test_modular_integral(self):
        with mp.workdps(60):
            for e in (0.25, 0.5, 1):
                for theta in (0.02, 0.1, 0.5):
                    row = entropy.known_terms(e, theta)
                    self.assertAlmostEqual(row['modular_G_integral'], row['modular_G_exact'], places=14)

    def test_symbolic_modular_series(self):
        theta = sp.Symbol('theta')
        series = sp.series(-sp.Rational(9, 2)*(1-theta/2*sp.cot(theta/2)),
                           theta, 0, 6).removeO().expand()
        self.assertEqual(series.coeff(theta, 2), -sp.Rational(3, 8))
        self.assertEqual(series.coeff(theta, 4), -sp.Rational(1, 160))

    def test_mixture_powers_and_endpoint(self):
        with mp.workdps(60):
            pure, half = entropy.known_terms(1, 0.2), entropy.known_terms(0.5, 0.2)
            self.assertEqual(half['modular_G_exact'], pure['modular_G_exact']/2)
            self.assertEqual(half['relative_entropy_G_theta4'], pure['relative_entropy_G_theta4']/4)
            zero = entropy.known_terms(0, 0.2)
            self.assertEqual(zero['entropy_G_theta4_polynomial'], 0)
            self.assertNotEqual(half['entropy_G_theta4_polynomial'], pure['entropy_G_theta4_polynomial']/2)

    def test_modular_remainder_only(self):
        with mp.workdps(70):
            rows = [entropy.known_terms(1, t) for t in (0.2, 0.1, 0.05)]
            for first, second in zip(rows, rows[1:]):
                ratio = first['modular_truncation_error_only']/second['modular_truncation_error_only']
                self.assertGreater(ratio, 63.9)
                self.assertLess(ratio, 64.2)

    def test_scope_replay_and_invalid_inputs(self):
        result = entropy.build()
        entropy.verify(json.loads(entropy.OUT.read_text()), result)
        for key in ('full_entropy_evaluated', 'bulk_order_G_entropy_reproduced',
                    'uniform_finite_G_error_bound', 'cross_theory_density_derivative_assumed',
                    'scalar_theta6_coefficient_claimed', 'novelty_established'):
            self.assertFalse(result[key], key)
        for e, theta in ((-0.1, 0.2), (1.1, 0.2), (0.5, 0), (0.5, 4)):
            with self.assertRaises(ValueError):
                entropy.known_terms(e, theta)


if __name__ == '__main__':
    unittest.main()
