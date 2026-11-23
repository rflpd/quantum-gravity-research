from pathlib import Path
import sys
import unittest

import numpy as np
from numpy.polynomial import polynomial as poly

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_horizon_refinement as refinement


class HorizonRefinementTests(unittest.TestCase):
    def test_inverse_radius_expansion(self):
        np.testing.assert_array_equal(refinement.inverse_radius_taylor([0,1],4),[.5,-.25,.125,-.0625,.03125])

    def test_first_coefficient_against_closed_form(self):
        omega=.375-.09j
        for b in (-.001,0,.001):
            p,c=refinement.horizon_coefficients(omega,b,6)
            A,B,C=.5-b/4,-.25-9*b/4,3/8-363*b/64
            expected=(C-A*B*p*(2*p+1))/(A*A*(2*p+1))
            self.assertAlmostEqual(abs(c[1]-expected),0,places=12)

    def test_full_series_residual(self):
        omega=.375-.09j
        b=.0003
        p,c=refinement.horizon_coefficients(omega,b,6)
        a0,a1,u0,u1=refinement.horizon_arrays(6)
        a,u=a0+b*a1,u0+b*u1
        P,Q=poly.polymul(a,a),poly.polymul(a,poly.polyder(a))
        at=lambda array,n:array[n] if 0<=n<len(array) else 0
        for n in range(7):
            terms=[(at(P,n-j+2)*(p+j)*(p+j-1)+at(Q,n-j+1)*(p+j)-at(u,n-j)
                    +(omega**2 if n==j else 0))*c[j] for j in range(n+1)]
            self.assertLess(abs(sum(terms)),1e-11*max(1,sum(abs(v) for v in terms)))


if __name__=='__main__':
    unittest.main()
