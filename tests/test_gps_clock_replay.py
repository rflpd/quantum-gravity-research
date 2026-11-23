import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from gps_clock_replay import parse_clock, weighted_series


class ClockReplay(unittest.TestCase):
    def header(self):
        return ['3.00 RINEX VERSION / TYPE', 'GPS TIME SYSTEM ID',
                'USN7 ANALYSIS CLK REF', 'END OF HEADER']

    def test_next_day_and_duplicate_guard(self):
        row = 'AS G01 2024 2 5 0 0 0.000000 2 1D-9 2D-12'
        _, data = parse_clock(self.header()+[row])
        self.assertEqual(data['AS:G01'][86400], (1e-9, 2e-12))
        with self.assertRaises(ValueError):
            parse_clock(self.header()+[row, row])
        with self.assertRaises(ValueError):
            parse_clock(self.header()+[row.replace('0.000000', '1.000000')])

    def test_difference_transfer(self):
        t = np.arange(2881)*30.
        f = 17/86400.
        bias = np.sin(2*np.pi*f*t)/(2*np.pi*f)
        measured = np.diff(bias)/30
        expected = np.sinc(f*30)*np.cos(2*np.pi*f*(t[:-1]+15))
        np.testing.assert_allclose(measured, expected, atol=5e-14)

    def test_shared_reference_survives_average(self):
        t = np.arange(2880)
        reference = np.sin(2*np.pi*7*t/2880)
        all_series = np.tile(-reference, (31, 1))
        average, weights = weighted_series(all_series)
        np.testing.assert_allclose(average, -reference, atol=1e-14)
        self.assertAlmostEqual(float(sum(weights)), 1)


if __name__ == '__main__':
    unittest.main()
