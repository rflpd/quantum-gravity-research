import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from clock_union_controls import statistics


class UnionControls(unittest.TestCase):
    def test_profile_likelihood_and_nuisance_invariance(self):
        rng = np.random.default_rng(311)
        a = rng.normal(size=(4, 4))
        v = a@a.T+np.eye(4)
        precision = np.linalg.inv(v)
        data = rng.normal(size=(10, 4))
        qn, qp, _ = statistics(data, v)
        for sl, q in [(slice(0, 2), qn), (slice(2, 4), qp)]:
            # Fix tested site's amplitude to zero, profile the other site's mean.
            free = np.eye(4)[:, 2:] if sl.start == 0 else np.eye(4)[:, :2]
            fit = np.linalg.solve(free.T@precision@free, free.T@precision@data.T)
            residual = data.T-free@fit
            direct = np.sum(residual*(precision@residual), axis=0)
            np.testing.assert_allclose(q, direct, atol=1e-12)
        shifted = data.copy()
        shifted[:, :2] += [1e6, -2e6]
        np.testing.assert_array_equal(statistics(shifted, v)[1], qp)


if __name__ == '__main__':
    unittest.main()
