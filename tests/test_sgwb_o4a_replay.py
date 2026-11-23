import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from sgwb_o4a_replay import estimate


class ReplayTests(unittest.TestCase):
    def test_weighted_mean(self):
        mean, sigma = estimate(np.array([1., 3.]), np.array([1., 2.]))
        self.assertAlmostEqual(mean, 1.4)
        self.assertAlmostEqual(sigma, np.sqrt(0.8))

    def test_invalid_uncertainty(self):
        with self.assertRaises(ValueError):
            estimate(np.array([1.]), np.array([0.]))


if __name__ == '__main__':
    unittest.main()
