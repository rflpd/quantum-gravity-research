import sys
import unittest
from pathlib import Path

import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_boundary_bessel as boundary


class BoundaryBesselTests(unittest.TestCase):
    def test_PBH_constant_and_quadratic_cancellation(self):
        z,p,C,afp,b0,F,A,B=sp.symbols('z p C afp b0 F A B')
        sigma=-C*afp/2
        # Compact Lie tensor: sym grad epsilon - 2 sigma I - z^2 Hess sigma.
        xx=C*(F-A-p*p*B/2)+C*p*p*b0/2-2*sigma+z*z*p*p*sigma
        yy=C*(F-A)-2*sigma
        subs={F:sp.pi/(2*z)-sp.pi*p*p*z/8,
              A:sp.pi/(2*z)+afp+sp.pi*p*p*z/8,
              B:b0-sp.pi*z-afp*z*z-sp.pi*p*p*z**3/12}
        for expression,sign in [(xx,1),(yy,-1)]:
            remainder=sp.expand(expression.subs(subs)-sign*C*sp.pi*p*p*z/4)
            self.assertEqual(remainder.coeff(z,0),0)
            self.assertEqual(remainder.coeff(z,2),0)

    def test_independent_radial_integrals(self):
        sample=boundary.coefficients('.5','.02')
        self.assertLess(sample['A_identity_error'],1e-25)
        self.assertLess(sample['A_rate_error'],.02)
        self.assertLess(sample['B_rate_error'],.02)


if __name__=='__main__':
    unittest.main()
