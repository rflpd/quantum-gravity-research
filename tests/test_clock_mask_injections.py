import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from clock_mask_injections import ou, residualize


class Controls(unittest.TestCase):
    def test_projection_matches_joint_fit(self):
        rng = np.random.default_rng(14)
        t = np.sort(rng.uniform(0, 20, 200))
        n = np.column_stack([np.ones(len(t)), t])
        x = np.column_stack([np.cos(t), np.sin(t)])
        y = x @ np.array([.8, .6]) + n @ np.array([7., -2.])
        r = residualize(x, n)
        projected = np.linalg.lstsq(r, residualize(y, n), rcond=None)[0]
        joint = np.linalg.lstsq(np.column_stack([x, n]), y, rcond=None)[0][:2]
        np.testing.assert_allclose(projected, joint, atol=1e-12)
        np.testing.assert_allclose(projected, [.8, .6], atol=1e-12)

    def test_irregular_ou_covariance(self):
        t = np.array([0., 600., 4200.])
        draws = ou(t, np.random.default_rng(91), 100000)
        expected = np.exp(-abs(t[:, None] - t[None, :]) / 3000.)
        np.testing.assert_allclose(np.cov(draws), expected, atol=.012)


if __name__ == '__main__':
    unittest.main()
