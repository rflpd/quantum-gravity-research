from pathlib import Path
import sys
import unittest

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import quartic_liouville_control as control


class QuarticLiouvilleTests(unittest.TestCase):
    def test_exact_chain_rule(self):
        result = control.transformation_check()
        self.assertTrue(result['passed'])
        self.assertEqual(result['zeroth_derivative_residual'], '0')

    def test_nonconstant_weight_requires_amplitude_change(self):
        result = control.transformation_check()
        self.assertNotEqual(result['omitting_amplitude_rescaling_leaves_first_derivative'], '0')

    def test_weight_and_omitted_terms(self):
        result = control.local_terms()
        self.assertTrue(result['passed'])
        self.assertEqual(len(result['samples']), 9)
        for row in result['samples']:
            pieces = row['delta_U_per_b1_at_M1']
            self.assertEqual(sum(sp.Rational(value) for value in pieces.values()), sp.Rational(row['total']))
            self.assertNotEqual(sp.Rational(row['omitted_if_weight_is_discarded']), 0)

    def test_constant_weight_limit_independent_substitution(self):
        x, k, U, w = sp.symbols('x k U w', positive=True)
        omega2 = k**2 + U/w
        psi = w**sp.Rational(-1, 4) * sp.exp(sp.I*k*sp.sqrt(w)*x)
        self.assertEqual(sp.simplify(sp.diff(psi, x, 2) + (omega2*w-U)*psi), 0)


if __name__ == '__main__':
    unittest.main()
