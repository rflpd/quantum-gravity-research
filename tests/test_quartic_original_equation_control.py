from pathlib import Path
import sys
import unittest

import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_original_equation_control as original
import quartic_response_control as transformed
import quartic_gr_global_control as gr


class QuarticOriginalTests(unittest.TestCase):
    def test_local_operator_transformation(self):
        s1,_,u1,w1,_=original.original_functions()
        _,(a1,_,v1)=transformed.prepared_operator()
        r=sp.Symbol('r')
        f=1-2/r
        w=16128*f/r**8
        derivative=sp.lambdify(r,f*sp.diff(f*sp.diff(w,r),r)/4,'numpy')
        for radius in (2.01,2.5,3.,6.,10.):
            fvalue=1-2/radius
            U0=fvalue*(6/radius**2-6/radius**3)
            self.assertAlmostEqual(a1(radius),s1(radius)-fvalue*w1(radius)/2,places=10)
            self.assertAlmostEqual(v1(radius),u1(radius)-w1(radius)*U0+derivative(radius),places=10)

    def test_zero_coupling_equations(self):
        settings=dict(match=3.,epsilon=1e-5,length=40.,angle=.7,order=12,rtol=1e-10,coupling=0)
        omega=.3736716844180418-.0889623156889357j
        self.assertLess(abs(original.original_mismatch(omega,settings)-gr.mismatch(omega,settings)),1e-7)


if __name__=='__main__':
    unittest.main()
