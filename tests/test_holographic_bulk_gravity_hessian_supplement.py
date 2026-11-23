import sys
import unittest
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_gravity_hessian as gravity
import holographic_bulk_gravity_hessian_supplement as supplement


class ExactQuadraticSupplementTests(unittest.TestCase):
    def test_centered_difference_exact(self):
        self.assertTrue(supplement.exact_identity())

    def test_entire_family_has_constant_determinant(self):
        with mp.workdps(40):
            for z in map(mp.mpf, ('.2', '.43', '.8', '1')):
                f, g, h, j = gravity.profiles('tracefree', z)
                self.assertEqual(f+g, 0)
                self.assertEqual(h+j, 0)


if __name__ == '__main__':
    unittest.main()
