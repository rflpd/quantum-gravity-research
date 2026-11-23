import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.stats import multivariate_t

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from clock_daily_predictive import posterior, assess


class DailyPredictive(unittest.TestCase):
    def test_joint_predictive_against_multivariate_t(self):
        train = [np.array([.2, -.4, .5]), np.array([1., -.7])]
        val = [np.array([.3, -.1]), np.array([.8])]
        a, b, kappas, centers, _ = posterior(train)
        scale = np.eye(3)
        scale[:2, :2] += 1/kappas[0]
        scale[2, 2] += 1/kappas[1]
        mean = np.array([centers[0], centers[0], centers[1]])
        expected = multivariate_t.logpdf(np.concatenate(val), loc=mean, shape=scale*b/a, df=2*a)
        self.assertAlmostEqual(assess(train, val, True)['joint_log_predictive_density_scaled_units'], expected, places=11)

    def test_single_group_models_agree_and_sparse_prior_finite(self):
        train, val = [np.array([.1])], [np.array([.2, -.8])]
        self.assertEqual(assess(train, val, True), assess(train, val, False))
        self.assertTrue(np.isfinite(assess(train, val, False)['joint_log_predictive_density_scaled_units']))


if __name__ == '__main__':
    unittest.main()
