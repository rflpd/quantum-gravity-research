from pathlib import Path
import sys
import unittest

import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import cubic_axial_operator_control as cubic


class CubicAxialTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.e=cubic.expressions()
        cls.checks=cubic.checks(cls.e)

    def test_redundant_direction_exactly_removed(self):
        self.assertEqual(self.checks['d58_speed_coordinate_residual'],'0')
        self.assertEqual(self.checks['d58_potential_coordinate_residual'],'0')
        self.assertNotEqual(self.checks['wrong_coordinate_sign_residual'],'0')

    def test_d10_operator_identity(self):
        self.assertTrue(all(v=='0' for v in self.checks['d10_minus_half_d9_plus_three_halves_d58_residuals'].values()))

    def test_horizon_and_gr_limit(self):
        self.assertTrue(all(v=='0' for v in self.checks['shifted_horizon_residuals'].values()))
        zeros={self.e[k]:0 for k in ('d58','d9','d10')}
        for key in ('a1','u1','shifted_a1','shifted_u1','h'):
            self.assertEqual(self.e[key].subs(zeros),0)

    def test_physical_cubic_direction_not_dropped(self):
        e=self.e
        self.assertNotEqual(sp.diff(e['w1'],e['d9']),0)
        self.assertNotEqual(sp.diff(e['shifted_u1'],e['d9']),0)


if __name__=='__main__':
    unittest.main()
