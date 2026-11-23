import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.linalg import block_diag, cholesky

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from gaussian_ringdown_check import marginal_log_likelihood


class GaussianMarginalizationTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(20260914)
        self.y = [rng.normal(size=n) for n in (9, 7)]
        self.m = [rng.normal(size=(n, 4)) for n in (9, 7)]
        matrices = [rng.normal(size=(n, n)) for n in (9, 7)]
        self.c = [a @ a.T + np.eye(len(a)) for a in matrices]
        self.l = [cholesky(c, lower=True) for c in self.c]

    def test_direct_dense_covariance_with_shared_quadratures(self):
        y, m = np.concatenate(self.y), np.concatenate(self.m)
        covariance = block_diag(*self.c) + m @ m.T
        direct = -.5 * (y @ np.linalg.solve(covariance, y) + np.linalg.slogdet(covariance)[1])
        self.assertAlmostEqual(marginal_log_likelihood(self.y, self.l, self.m), direct, places=11)

    def test_detector_order_does_not_change_likelihood(self):
        self.assertAlmostEqual(marginal_log_likelihood(self.y, self.l, self.m),
            marginal_log_likelihood(self.y[::-1], self.l[::-1], self.m[::-1]), places=11)

    def test_zero_signal_is_noise_density(self):
        expected = sum(-.5 * (y @ np.linalg.solve(c, y) + np.linalg.slogdet(c)[1])
                       for y, c in zip(self.y, self.c))
        self.assertAlmostEqual(marginal_log_likelihood(self.y, self.l, [m * 0 for m in self.m]),
                               expected, places=11)

    def test_strain_rescaling_changes_only_density_units(self):
        k = 7.
        original = marginal_log_likelihood(self.y, self.l, self.m)
        scaled = marginal_log_likelihood([k*y for y in self.y], [k*l for l in self.l], [k*m for m in self.m])
        self.assertAlmostEqual(scaled, original - sum(map(len, self.y)) * np.log(k), places=11)

    def test_reject_bad_inputs(self):
        with self.assertRaises(ValueError):
            marginal_log_likelihood(self.y, self.l[:1], self.m)
        with self.assertRaises(ValueError):
            marginal_log_likelihood(self.y, [self.l[0].T, self.l[1]], self.m)
        with self.assertRaises(ValueError):
            marginal_log_likelihood([self.y[0] * np.nan, self.y[1]], self.l, self.m)


if __name__ == "__main__":
    unittest.main()
