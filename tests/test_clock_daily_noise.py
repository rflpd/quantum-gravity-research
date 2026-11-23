import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from clock_daily_noise import decompose


class DailyNoise(unittest.TestCase):
    def test_variance_identity(self):
        groups = [np.array([0., 2.]), np.array([4., 6., 8.])]
        result = decompose(groups)
        self.assertAlmostEqual(result['within_sum_squares'], 10)
        self.assertAlmostEqual(result['between_sum_squares'], 30)
        self.assertAlmostEqual(result['total_sum_squares'], 40)
        self.assertAlmostEqual(result['between_fraction'], .75)


if __name__ == '__main__':
    unittest.main()
