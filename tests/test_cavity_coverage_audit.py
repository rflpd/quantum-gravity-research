import unittest
import numpy as np
from scripts.cavity_coverage_audit import coverage


class CoverageTest(unittest.TestCase):
    def test_brute_windows_and_union(self):
        rng = np.random.default_rng(613)
        for size in (1, 10, 50, 200):
            mask = rng.random(size) > .15
            for m in (1, 3, 10):
                width = 3*m-1
                starts = [i for i in range(size-width+1) if mask[i:i+width].all()]
                union = set(j for i in starts for j in range(i, i+width))
                row = coverage(mask, m)
                self.assertEqual(row['complete_windows'], len(starts))
                self.assertEqual(row['samples_in_eligible_runs'], len(union))

    def test_single_window_is_retained(self):
        row = coverage([False]+[True]*8+[False], 3)
        self.assertEqual(row['complete_windows'], 1)
        self.assertEqual(row['largest_run_window_fraction'], 1)

    def test_empty_mask(self):
        row = coverage([], 1)
        self.assertEqual(row['complete_windows'], 0)
        self.assertIsNone(row['retained_window_fraction'])


if __name__ == '__main__':
    unittest.main()
