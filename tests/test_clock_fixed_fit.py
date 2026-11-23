import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from clock_fixed_fit import design, fit_fixed


class FixedFit(unittest.TestCase):
    def test_recovery_and_dense_gls(self):
        rng = np.random.default_rng(62)
        t = np.sort(rng.uniform(0, 200000, 60))
        x = design(t)
        beta = np.array([2., -.3, .8, .6])*1e-15
        model = {'OU_variance_fraction': .3, 'tau_seconds': 1800., 'total_sigma_fractional': 2e-15}
        fitted, cov = fit_fixed(t, x@beta, model)
        np.testing.assert_allclose(fitted, beta, rtol=1e-12, atol=1e-28)
        c = (.3*np.exp(-abs(t[:, None]-t[None, :])/1800)+.7*np.eye(len(t)))*4e-30
        dense_cov = np.linalg.inv(x.T@np.linalg.solve(c, x))
        np.testing.assert_allclose(cov, dense_cov, rtol=1e-12, atol=1e-44)
        y = x@beta+rng.normal(size=len(t))*1e-15
        dense_beta = dense_cov@x.T@np.linalg.solve(c, y)
        np.testing.assert_allclose(fit_fixed(t, y, model)[0], dense_beta, rtol=1e-12, atol=1e-28)


if __name__ == '__main__':
    unittest.main()
