import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.interpolate import PchipInterpolator

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_source_consistent as subject


class ConsistentSourceTests(unittest.TestCase):
    def test_dependent_sum_survives_interpolation(self):
        centers = np.arange(4.)
        xx, yy = np.array([1., 2., 3., 7.]), np.array([5., 4., 8., 9.])
        table = np.column_stack([np.ones(4), xx+yy, xx, yy])
        positions = np.array([.5, 1.5, 2.5])
        independent_all = PchipInterpolator(centers, table, axis=0)(positions)
        self.assertGreater(np.max(abs(independent_all[:, 1]-independent_all[:, 2]-independent_all[:, 3])), .01)
        result = subject.interpolate(centers, table, positions)
        np.testing.assert_array_equal(result[:, 1], result[:, 2]+result[:, 3])
        self.assertTrue(np.all(result > 0))

    def test_outside_source_interval_rejected(self):
        with self.assertRaises(ValueError):
            subject.interpolate(np.arange(4.), np.ones((4, 4)), [-.1])


if __name__ == '__main__':
    unittest.main()
