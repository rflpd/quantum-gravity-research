from fractions import Fraction
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_modular_product as product


class ModularProductTests(unittest.TestCase):
    def test_exact_geometric_moments(self):
        self.assertEqual(product.geometric_moments(6), [1, 2, 6, 26, 150, 1082, 9366])
        self.assertEqual(product.geometric_tail(4, 0), Fraction(150))
        self.assertEqual(product.geometric_tail(0, 10), Fraction(1, 1024))

    def test_tail_recursion(self):
        for k in (2, 4, 6):
            for n in (2, 7, 20):
                self.assertEqual(product.geometric_tail(k, n-1)-product.geometric_tail(k, n),
                                 Fraction(n**k, 2**n))

    def test_invalid_cutoffs(self):
        for m in (0., -1., float('inf'), float('nan')):
            with self.assertRaises(ValueError):
                product.unbounded_control(m)
        for order, cutoff in ((-1, 2), (2, -1), (2, 1.5)):
            with self.assertRaises(ValueError):
                product.geometric_tail(order, cutoff)

    def test_graph_and_holder_bounds(self):
        r = product.unbounded_control(8.)
        self.assertLessEqual(r['sixth_bound_ratio'], 1.)
        self.assertLessEqual(r['holder_ratio'], 1.)
        self.assertAlmostEqual(r['product_error_squared'], r['modular_image_error_squared'], places=10)

    def test_bounded_domain_criterion_without_inverse(self):
        a, p = product.B, product.PROBABILITY
        h8, h4 = np.diag(p**.125), np.diag(p**.25)
        u, w = h4@a@h4, h8@a@h8
        np.testing.assert_allclose(h8@a@u, w@w@h8, atol=1e-13)

    def test_positive_coefficient_polarization(self):
        r = product.polarization_control()
        self.assertLess(r['absolute_error'], 1e-10)
        self.assertGreater(r['wrong_sign_error'], 1.)

    def test_state_relative_norm_not_ordinary_moment(self):
        w = product.sandwich(product.B, .125)
        ordinary = float(np.dot(product.PROBABILITY, np.diag(np.linalg.matrix_power(product.B, 4)).real))
        self.assertLess(product.hs_square(w@w), ordinary)

    def test_replay_rejects_scope_change(self):
        with self.assertRaises(AssertionError):
            product.domain.compare(dict(Q_equals_D2=False), dict(Q_equals_D2=True))


if __name__ == '__main__':
    unittest.main()
