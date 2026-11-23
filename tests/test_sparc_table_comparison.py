import unittest
import numpy as np
from scripts.sparc_table_comparison import compare_arrays


class ComparisonTests(unittest.TestCase):
    def test_exact_and_changed_column(self):
        data = np.array([[1., -2.], [3., 4.]])
        self.assertTrue(compare_arrays(data, data.copy())['exact'])
        changed = data.copy()
        changed[0, 1] += .01
        result = compare_arrays(data, changed)
        self.assertFalse(result['exact'])
        self.assertEqual(result['unequal_by_column'], [0, 1])

    def test_shape_and_nonfinite(self):
        self.assertFalse(compare_arrays(np.ones((2, 2)), np.ones((3, 2)))['exact'])
        with self.assertRaises(ValueError):
            compare_arrays(np.array([[np.nan]]), np.array([[np.nan]]))
