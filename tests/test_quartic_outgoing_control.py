from pathlib import Path
import sys
import unittest

import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_outgoing_control as control


class QuarticOutgoingTests(unittest.TestCase):
    def test_leading_outgoing_sign(self):
        omega=sp.Rational(2,5)-sp.I/10
        coefficients,residuals,_=control.outgoing_coefficients(omega,2,order=3)
        self.assertEqual(sp.simplify(coefficients[1]-3*sp.I/omega),0)
        self.assertTrue(all(value==0 for value in residuals))
        self.assertNotEqual(sp.simplify(coefficients[1]+3*sp.I/omega),0)

    def test_coordinate_and_first_physical_order(self):
        result=control.calculate()
        self.assertTrue(result['all_checks_pass'])
        for row in result['rows']:
            self.assertEqual(row['first_unshifted_quartic_correction_order'],9)
            self.assertEqual(row['coordinate_change_residuals'],['0']*9)

    def test_reject_degenerate_frequency(self):
        with self.assertRaises(ValueError):
            control.outgoing_coefficients(0,2)

    def test_first_order_truncation(self):
        b=control.B
        self.assertEqual(control.linear((1+2*b)*(3+4*b)),3+10*b)


if __name__=='__main__':
    unittest.main()
