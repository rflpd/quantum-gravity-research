import unittest
import numpy as np
from scripts.sparc_nested_calibration import coverage_interval


class CalibrationTests(unittest.TestCase):
    def test_coverage_includes_both_signs_and_boundary(self):
        result = coverage_interval(np.array([-2.,-1.,0.,1.,2.]),1)
        self.assertEqual(result['count'],3)
        self.assertEqual(result['total'],5)
        self.assertLess(result['wilson95'][0],.6)
        self.assertGreater(result['wilson95'][1],.6)

    def test_perfect_coverage_still_has_uncertainty(self):
        result = coverage_interval(np.zeros(8),2)
        self.assertEqual(result['count'],8)
        self.assertGreater(result['wilson95'][0],0)
        self.assertLess(result['wilson95'][0],1)
