import unittest
import numpy as np
from scripts.cavity_stability_pilot import mdev


class StabilityTest(unittest.TestCase):
    def test_direct_frequency_sum_with_gap(self):
        y = np.random.default_rng(591).normal(size=120)
        valid = np.ones(120, dtype=bool)
        valid[50:55] = False
        for m in (1, 3, 10):
            sums = []
            for i in range(len(y) - 3*m + 2):
                if valid[i:i+3*m-1].all():
                    sums.append(sum(y[i+j+k+m] - y[i+j+k]
                                    for j in range(m) for k in range(m)) / m**2)
            estimate, n = mdev(y, valid, m)
            self.assertEqual(n, len(sums))
            self.assertAlmostEqual(estimate, np.sqrt(np.mean(np.square(sums))/2), 13)

    def test_offset_invariance_and_linear_ramp(self):
        y = np.arange(120, dtype=float)
        for m in (1, 3, 10):
            value, _ = mdev(y, np.ones(120, dtype=bool), m)
            shifted, _ = mdev(y+100, np.ones(120, dtype=bool), m)
            self.assertAlmostEqual(value, m / np.sqrt(2))
            self.assertAlmostEqual(value, shifted)

    def test_no_windows(self):
        with self.assertRaises(ValueError):
            mdev(np.ones(20), np.zeros(20, dtype=bool), 3)


if __name__ == '__main__':
    unittest.main()
