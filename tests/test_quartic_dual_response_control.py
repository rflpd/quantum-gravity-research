from fractions import Fraction
from pathlib import Path
import sys
import unittest

from numpy.polynomial import polynomial as poly

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_dual_response_control as dual
import quartic_sign_audit as source
import quartic_gr_global_control as gr


class DualQuarticTests(unittest.TestCase):
    def test_source_potential(self):
        a0,a1,u0,u1=dual.arrays()
        for r in (Fraction(5,2),Fraction(3),Fraction(6)):
            expected=(1-2/r)*source.potentials(1,r,2,0)['Cdual2_axial']
            self.assertAlmostEqual(poly.polyval(1/float(r),u1),float(expected),places=11)
        self.assertEqual(list(a1),[0.])

    def test_zero_coupling_mismatch(self):
        settings=dict(match=3.,epsilon=1e-5,length=60.,angle=.7,order=16,rtol=2e-11,coupling=0)
        omega=.3736716844180418-.0889623156889357j
        self.assertLess(abs(dual.mismatch(omega,settings)-gr.mismatch(omega,settings)),1e-7)

    def test_dual_normalization(self):
        self.assertEqual(source.source_to_canonical_couplings(0,1,1,2),[0,Fraction(-1,4)])


if __name__=='__main__':
    unittest.main()
