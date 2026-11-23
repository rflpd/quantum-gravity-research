"""Coupled off-shell current/action comparison with consistent F=dA jets."""
from fractions import Fraction as F
import unittest

from scripts import weak_loop_mixed_current as mixed


def fixtures():
    field = {(i, j): F(i-j, 3) for i in range(4) for j in range(4)}
    h = {(i, j): F((i+1)*(j+1)+(i == j), 5) for i in range(4) for j in range(4)}
    return field, h, tuple(map(F, (1, -2, 3, 1))), tuple(map(F, (2, 1, -1, 3))), tuple(map(F, (-1, 3, 2, -2)))


class MixedCurrentTest(unittest.TestCase):
    def test_action_current_green_identity(self):
        field, h, p, a, q = fixtures()
        for signature in ((1, 1, 1, 1), (-1, 1, 1, 1)):
            for factor in (F(1), F(2, 3)):
                wave = tuple(factor*v for v in q)
                result = mixed.audit_case(field, h, p, a, wave, signature)
                with self.subTest(signature=signature, factor=factor):
                    self.assertEqual(result['residual'], 0)
                    self.assertNotEqual(result['divergence'], 0)

    def test_missing_curvature_gradient_detected(self):
        result = mixed.audit_case(*fixtures(), (-1, 1, 1, 1), omit=True)
        self.assertNotEqual(result['residual'], 0)

    def test_pure_gauge_action_and_zero_background(self):
        field, h, p, a, q = fixtures()
        signature = (-1, 1, 1, 1)
        self.assertEqual(mixed.mixed_action(field, h, p, q, q, signature), 0)
        zero = {i: F(0) for i in field}
        self.assertEqual(mixed.mixed_current(zero, h, p, a, q, signature), [0]*4)


if __name__ == '__main__':
    unittest.main()
