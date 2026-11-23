import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from clock_noise_profile import innovations, fit


class NoiseProfile(unittest.TestCase):
    def test_dense_likelihood(self):
        t = np.array([0., 300., 900., 4000., 10000., 15000.])
        y = np.array([.2, -.7, .9, -.1, .3, .4])
        for f in [0., .4, .99]:
            c = f*np.exp(-abs(t[:, None]-t[None, :])/1800)+(1-f)*np.eye(len(t))
            w, ld = innovations(t, np.eye(len(t)), f, 1800)
            np.testing.assert_allclose(w@c@w.T, np.eye(len(t)), atol=1e-12)
            self.assertAlmostEqual(ld, np.linalg.slogdet(c)[1], places=11)
            x = np.column_stack([np.ones(len(t)), (t-t.mean())/86400])
            beta = np.linalg.solve(x.T@np.linalg.solve(c, x), x.T@np.linalg.solve(c, y))
            residual = y-x@beta
            variance = residual@np.linalg.solve(c, residual)/len(t)
            nll = .5*(len(t)*(np.log(2*np.pi*variance)+1)+np.linalg.slogdet(c)[1])
            self.assertAlmostEqual(fit(t, y, f, 1800)['nll_scaled_units'], nll, places=10)


if __name__ == '__main__':
    unittest.main()
