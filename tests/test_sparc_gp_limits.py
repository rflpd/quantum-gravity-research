import unittest
import numpy as np
from scripts.sparc_ddo154_gp_limits import constant_terms, dense_loglike, eigen_loglike, perturbation_bound, select_states


class GPLimitTests(unittest.TestCase):
    def test_rank_one_and_zero(self):
        r, d = np.array([2., -3., 4.]), np.array([.01, 2., 7.])
        for a in (0., 1e-8, 1., 1e5):
            c = np.diag(d)+a*np.ones((3, 3))
            self.assertAlmostEqual(constant_terms(r, d, a)['loglike'], dense_loglike(r, c), places=7)
            self.assertAlmostEqual(eigen_loglike(r, d, np.ones((3, 3)), a), dense_loglike(r, c), places=6)

    def test_perturbation_bound(self):
        c = np.diag([1., 3.])
        r = np.array([2., -1.])
        actual = c+np.array([[0., .1], [.1, 0.]])
        eta, bound = perturbation_bound(r, c, actual)
        self.assertLess(eta, 1.)
        self.assertLess(abs(dense_loglike(r, actual)-dense_loglike(r, c)), bound)
        self.assertIsNone(perturbation_bound(r, c, 3*c)[1])

    def test_selection_unique_and_endpoints(self):
        x = np.zeros((3, 5))
        x[:, 4] = [-2, 0, 3]
        self.assertEqual(select_states(x, np.zeros(3)), [(0, 0), (1, 1), (5, 2)])

    def test_invalid_variance(self):
        for d, a in (([0.], 1.), ([1.], -1.)):
            with self.assertRaises(ValueError):
                constant_terms([1.], d, a)
