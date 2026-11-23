import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from clock_training_noise import selected_values, structure, summary


class TrainingBoundary(unittest.TestCase):
    def test_unselected_and_late_values_not_converted(self):
        lines = [b'60001.000000 2e-15 1 0 0',
                 b'60002.000000 NOT_A_NUMBER 1 0 0',
                 b'60040.000000 DO_NOT_PARSE 1 0 0']
        self.assertEqual(selected_values(lines, {60001000000}, '2'), {60001000000: 1e-15})
        with self.assertRaises(ValueError):
            selected_values(lines, {60040000000}, '1')

    def test_invalid_selected_fails(self):
        with self.assertRaises(ValueError):
            selected_values([b'60001.000000 nan 1 0 0'], {60001000000}, '1')

    def test_explicit_seven_column_channel(self):
        line = b'60001.000000 2e-15 1 0 0 0 0'
        self.assertEqual(selected_values([line], {60001000000}, '2', 7),
                         {60001000000: 1e-15})
        with self.assertRaises(ValueError):
            selected_values([line], {60001000000}, '2', 5)

    def test_structure_pairs_and_detrend(self):
        t = np.arange(8.)*600
        y = 2+3*t/86400
        s, residual = summary(t, y)
        self.assertAlmostEqual(s['slope_per_day'], 3)
        rows = structure(t, y, residual)
        self.assertEqual(rows[0]['pair_count'], 7)
        self.assertAlmostEqual(rows[0]['mean_square_difference_raw'], (3*600/86400)**2)
        self.assertLess(rows[0]['mean_square_difference_detrended'], 1e-28)


if __name__ == '__main__':
    unittest.main()
