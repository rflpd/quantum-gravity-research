import unittest
import numpy as np
from scripts.lattice_summary_replay import summary


class SummaryTests(unittest.TestCase):
    def test_known(self):
        r = summary([1, 3], [1, 1])
        self.assertEqual(r['mean'], 2)
        self.assertAlmostEqual(r['standard_error'], 1/np.sqrt(2))
        self.assertEqual(r['reduced_chi_squared'], 2)
        self.assertAlmostEqual(r['scaled_error'], 1)

    def test_invariances(self):
        a = summary([1, 4, 8], [1, 2, 3])
        b = summary([8, 1, 4], [3, 1, 2])
        c = summary([10, 40, 80], [10, 20, 30])
        for k in a:
            self.assertAlmostEqual(a[k], b[k])
        self.assertAlmostEqual(c['mean'], a['mean']*10)
        self.assertAlmostEqual(c['scaled_error'], a['scaled_error']*10)
        self.assertAlmostEqual(c['reduced_chi_squared'], a['reduced_chi_squared'])

    def test_rejection(self):
        for errors in ([0, 1], [-1, 1], [np.nan, 1], [1]):
            with self.assertRaises(ValueError):
                summary([1, 2], errors)
