import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from clock_predictive_controls import precision_apply, local_weights, predictive_score


class PredictiveControls(unittest.TestCase):
    def test_dense_precision_and_covariance(self):
        t = np.array([0., 31., 190., 1100., 1800., 4000., 11000., 19000.])
        c = np.exp(-abs(t[:, None]-t[None, :])/3000.)
        np.testing.assert_allclose(precision_apply(t, np.eye(len(t))), np.linalg.inv(c), atol=1e-11)
        w = local_weights(t, 0)
        rng = np.random.default_rng(41)
        projected = w@np.linalg.cholesky(c)@rng.normal(size=(len(t), 100000))
        expected = w@c@w.T
        np.testing.assert_allclose(np.cov(projected), expected, rtol=.03, atol=.001)

    def test_predictive_density(self):
        from scipy.stats import multivariate_normal
        c = np.eye(4)
        c[:2, 2:] = c[2:, :2] = .2*np.eye(2)
        draw = np.array([[1., 2., 1.1, 1.8]])
        direct = multivariate_normal.logpdf(draw[0, 2:], mean=draw[0, :2], cov=1.6*np.eye(2))
        direct -= multivariate_normal.logpdf(draw[0, 2:], mean=np.zeros(2), cov=np.eye(2))
        np.testing.assert_allclose(predictive_score(draw, c, 0, 1), direct, atol=1e-12)


if __name__ == '__main__':
    unittest.main()
