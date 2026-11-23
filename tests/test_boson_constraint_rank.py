import unittest
import numpy as np
from scripts.boson_constraint_rank import design


class ConstraintRankTests(unittest.TestCase):
    def test_exact_null_direction_with_positive_weights(self):
        x = np.linspace(0, 1, 101)
        for weights in (np.ones_like(x), 1+x*x):
            matrix = weights[:, None]*design(x)
            np.testing.assert_array_equal(matrix@np.array([0, 0, 0, 1, 1]),
                                          np.zeros_like(x))
            self.assertEqual(np.linalg.matrix_rank(matrix), 4)

    def test_only_constraint_outside_null_plane_adds_rank(self):
        matrix = design(np.linspace(0, 1, 101))
        self.assertEqual(np.linalg.matrix_rank(np.vstack((matrix, [0, 0, 0, 1, 0]))), 5)
        self.assertEqual(np.linalg.matrix_rank(np.vstack((matrix, [0, 0, 0, 1, -1]))), 4)


if __name__ == '__main__':
    unittest.main()
