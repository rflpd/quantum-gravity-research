import unittest
from fractions import Fraction as F
from scripts.relational_sensitivity_gate import bound


class SensitivityGateTests(unittest.TestCase):
    def test_angular_bound_and_saturation(self):
        for x in (F(1, 10), F(1, 2), F(1)):
            for y in (F(1, 10), F(1, 2), F(1)):
                for cosine in (F(-1), F(0), F(1, 2), F(1)):
                    bracket = (x*x + y*y)/3 + x*y*(F(1, 3)-cosine*cosine)
                    self.assertGreaterEqual(bracket, 0)
                    self.assertLessEqual(bracket, 1)
        self.assertEqual((F(1)+F(1))/3 + F(1, 3), 1)

    def test_collinear_energy_difference(self):
        x, y = F(2, 3), F(3, 4)
        self.assertEqual((x*x+y*y)/3+x*y*(F(1, 3)-1), (x-y)**2/3)

    def test_scaling_and_zero_temperature(self):
        base = bound(1e6, 1, 1)
        self.assertAlmostEqual(bound(2e6, 3, 5)/base, 60)
        # Algebraic limit only: finite-time Markov validity fails at T=0.
        self.assertEqual(bound(1e6, 0, 1), 0)


if __name__ == '__main__':
    unittest.main()
