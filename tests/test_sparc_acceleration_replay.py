import unittest
import numpy as np
from scripts.sparc_acceleration_replay import accelerations, compare_counts


class AccelerationTests(unittest.TestCase):
    def test_signed_gas_and_si(self):
        data = np.array([[1., 100., 2., -10., 20., 10., 0., 0.]])
        expected = np.array([[170., 10000.]]) * (1e6/3.085677581491367e19)
        np.testing.assert_allclose(accelerations(data), expected, rtol=1e-14)

    def test_invalid_radius(self):
        with self.assertRaises(ValueError):
            accelerations(np.zeros((1, 8)))

    def test_duplicate_counts_not_individual_matches(self):
        result = compare_counts([[-11., -10.], [-11., -10.]], [[-11., -10.]])
        self.assertEqual(result['matched_multiplicity'], 1)
        self.assertEqual(result['ambiguous_shared_cells'], 1)
