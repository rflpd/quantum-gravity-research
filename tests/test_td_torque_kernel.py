import unittest
import numpy as np
from scripts.td_torque_kernel import spectral, position_difference


class TorqueKernelTests(unittest.TestCase):
    def test_point_normalization(self):
        self.assertAlmostEqual(spectral([[1, 0, 0]], [1]), 1/(6*np.sqrt(np.pi)), places=12)

    def test_axis_and_mass_scaling(self):
        self.assertEqual(spectral([[0, 0, 2]], [1]), 0.)
        self.assertAlmostEqual(spectral([[1, 0, 0]], [2]), 4*spectral([[1, 0, 0]], [1]), places=13)

    def test_independent_position_control(self):
        points, masses = [[1, 0, .2], [-.4, .7, -.3]], [1, .6]
        a = position_difference(points, masses, .001)
        b = position_difference(points, masses, .0005)
        self.assertAlmostEqual(spectral(points, masses), (4*b-a)/3, places=11)

    def test_invalid_mass(self):
        with self.assertRaises(ValueError):
            spectral([[1, 0, 0]], [-1])


if __name__ == '__main__':
    unittest.main()
