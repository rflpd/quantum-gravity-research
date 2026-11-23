import unittest
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
from scripts.sparc_rounding_gate import feasible_radius, input_bounds
from scripts.sparc_acceleration_replay import accelerations


class RoundingTests(unittest.TestCase):
    def test_shared_radius_rejects_separate_axis_matches(self):
        numerator = np.array([1., 1.])
        target = np.array([[1., 2.]])
        self.assertFalse(feasible_radius((.4, 1.1), numerator, numerator, target, target)[0])
        target = np.array([[1., 1.]])
        self.assertTrue(feasible_radius((.4, 1.1), numerator, numerator, target, target)[0])

    def test_signed_bounds_contain_central_values(self):
        row = np.array([1., 100., 2., -10., 20., 10., 0., 0.])
        radius, low, high = input_bounds(row)
        central = accelerations(row[None, :])
        self.assertTrue(feasible_radius(radius, low, high, central, central)[0])

    def test_capacity_and_augmenting_path(self):
        graph = csr_matrix([[1, 1], [1, 0], [1, 0]])
        match = maximum_bipartite_matching(graph, perm_type='column')
        self.assertEqual(len(match), 3)
        self.assertEqual(np.sum(match >= 0), 2)
        self.assertEqual(len(set(match[match >= 0])), 2)
