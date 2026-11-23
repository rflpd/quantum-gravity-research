import unittest
import numpy as np
from scripts.sparc_local_sample import galaxy_folds
from scripts.sparc_forward_model import predict_velocity


class LocalModelTests(unittest.TestCase):
    def setUp(self):
        self.data = np.array([[1., 100., 2., -10., 20., 10., 0., 0.]])

    def test_fold_order_independence(self):
        names = ['g'+str(i) for i in range(153)]
        folds = galaxy_folds(names)
        self.assertEqual(folds, galaxy_folds(names[::-1]))
        self.assertEqual(sorted(list(folds.values()).count(i) for i in range(5)), [30,30,31,31,31])
        with self.assertRaises(ValueError):
            galaxy_folds(['x', 'x'])

    def test_distance_and_projection(self):
        base = predict_velocity(self.data, 1., 60., 60.)
        np.testing.assert_allclose(predict_velocity(self.data, 4., 60., 60.), 2*base)
        np.testing.assert_allclose(predict_velocity(self.data, 1., 30., 60.), base/np.sqrt(3))

    def test_newtonian_limit_and_invalid_force(self):
        v = predict_velocity(self.data, 1., 60., 60., a0=1e-30)
        np.testing.assert_allclose(v, np.sqrt(170.))
        bad = self.data.copy()
        bad[:, 3] = -1000.
        with self.assertRaises(ValueError):
            predict_velocity(bad, 1., 60., 60.)
