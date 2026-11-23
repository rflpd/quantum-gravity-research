import sys
from pathlib import Path
import unittest

import numpy as np
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_lapse_source import probe,reference_check


class LapseSourceTests(unittest.TestCase):
    def test_half_density_lapse_operator(self):
        x,y,e = s.symbols('x y e')
        F = s.Function('F')(x,y)
        f = s.Function('f')(x,y)
        # g=diag(1,exp(2*e*F)); U=exp(e*F/2).
        scalar = s.exp(-e*F/2)*f
        op = s.exp(-e*F/2)*(s.diff(s.exp(e*F)*s.diff(scalar,x),x)+
                            s.diff(s.exp(-e*F)*s.diff(scalar,y),y))
        linear = s.diff(op,e).subs(e,0)
        expected = -2*s.diff(F*s.diff(f,y),y)-(s.diff(F,x,2)+s.diff(F,y,2))*f/2
        self.assertEqual(s.simplify(linear-expected),0)

    def test_probe_derivatives(self):
        x,y,h = .2,.013,1e-5
        val,first,lap = probe(np.array(x),np.array(y))
        yp = probe(np.array(x),np.array(y+h))[0]
        ym = probe(np.array(x),np.array(y-h))[0]
        xp = probe(np.array(x+h),np.array(y))[0]
        xm = probe(np.array(x-h),np.array(y))[0]
        self.assertLess(abs((yp-ym)/(2*h)/first-1),1e-6)
        self.assertLess(abs((xp+xm+yp+ym-4*val)/(h*h)/lap-1),1e-5)

    def test_reference_support(self):
        row = reference_check()
        self.assertGreater(abs(row['explicit']),1e-4)
        self.assertLess(abs(row['residual']),1e-12)
        self.assertEqual(row['contact_residual'],0.)
        self.assertEqual(row['support_residual'],0.)


if __name__ == '__main__':
    unittest.main()
