import unittest

from scripts.birefringence_quality import weight_metrics


class WeightMetricsTest(unittest.TestCase):
    def test_uniform(self):
        self.assertEqual(weight_metrics([1, 1, 1, 1])['ess'], 4)

    def test_concentrated(self):
        self.assertEqual(weight_metrics([0, 0, 5])['ess'], 1)

    def test_independent_formula_and_scale(self):
        for scale in (1, 1e-200, 1e200):
            self.assertAlmostEqual(weight_metrics([scale, 2*scale, 3*scale])['ess'], 36/14)

    def test_invalid(self):
        for values in ([], [0, 0], [-1, 2], [float('nan')], [float('inf')], [[1]]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                weight_metrics(values)


if __name__ == '__main__':
    unittest.main()
