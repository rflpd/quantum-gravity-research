import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from clock_gls_controls import whiten


class Whitening(unittest.TestCase):
    def test_dense_covariance_and_joint_fit(self):
        t = np.array([0., 0., 70., 800., 1000., 3000., 4000., 8000.])
        site = np.array([0, 1, 1, 0, 1, 0, 1, 1])
        c = np.exp(-abs(t[:, None]-t[None, :])/3000.)
        c *= np.where(site[:, None] == site[None, :], 1., .5)
        w = whiten(t, site, np.eye(len(t)))
        np.testing.assert_allclose(w@c@w.T, np.eye(len(t)), atol=1e-12)
        rng = np.random.default_rng(11)
        x, y = rng.normal(size=(8, 3)), rng.normal(size=8)
        kalman = np.linalg.lstsq(w@x, w@y, rcond=None)[0]
        dense = np.linalg.solve(x.T@np.linalg.solve(c, x), x.T@np.linalg.solve(c, y))
        np.testing.assert_allclose(kalman, dense, atol=1e-12)


if __name__ == '__main__':
    unittest.main()
