"""Exact interval enclosure, not a numerical sampling proof."""
from fractions import Fraction as F
import unittest
from scripts.allfield_interchange_domain import bounds


class InterchangeDomainTest(unittest.TestCase):
    def test_positive_metric_and_frequency_gap(self):
        result = bounds()
        self.assertTrue(result['positive'])
        self.assertTrue(result['frequency_in_half_to_seven_tenths'])
        self.assertGreater(result['g00'][0], F(12, 5))
        self.assertLess(result['g00'][1], F(5, 2))
        self.assertGreater(result['frequency_squared'][0], F(1, 4))
        self.assertLess(result['frequency_squared'][1], F(49, 100))

    def test_wide_domain_not_certified(self):
        result = bounds(F(2))
        self.assertFalse(result['positive'])
        self.assertIsNone(result['frequency_squared'])
        self.assertFalse(result['frequency_in_half_to_seven_tenths'])

    def test_low_proper_time_curvature_cancellation(self):
        # Ricci piece -tR/18, Riemann piece -tR/36, subtraction +tR/12.
        self.assertEqual(-F(1, 18)-F(1, 36)+F(1, 12), 0)
        self.assertNotEqual(-F(1, 18)-F(1, 36), 0)


if __name__ == '__main__':
    unittest.main()
