import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_normal_anisotropic import angular


class AnisotropicNormalTests(unittest.TestCase):
    def test_stabilized_angular_integral(self):
        for r in (.1, 1., 10., 100.):
            self.assertAlmostEqual(angular(r, 1.), angular(r, 1., stable=False), delta=1e-10)

    def test_zero_momentum(self):
        self.assertEqual(angular(1., 0.), 0.)

    def test_predicted_log(self):
        for p in (.5, 1., 2.):
            self.assertAlmostEqual(1e12*angular(1e6, p)/(3*p*p/32), 1., delta=1e-4)


if __name__ == '__main__':
    unittest.main()
