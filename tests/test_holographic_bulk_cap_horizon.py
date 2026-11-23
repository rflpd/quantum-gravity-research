import sys
import unittest
from pathlib import Path

import numpy as np
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_horizon import BALL,Horizon,coefficients


class CapHorizonTests(unittest.TestCase):
    def test_affine_null(self):
        p,R,u = s.symbols('p R u',positive=True)
        X = s.Matrix([R*p/(1+p),R*(1-u*u)/(1+u*u)/(1+p),2*R*u/(1+u*u)/(1+p)])
        v = X.diff(p)
        self.assertEqual(s.factor(-v[0]**2+v[1]**2+v[2]**2),0)
        self.assertTrue(all(s.factor(a)==0 for a in X.diff(p,2)-2*v[1]/X[1]*v))

    def test_leg_mapping(self):
        y,p,ux,uy = .5,3.,.1,-.4
        t,z,x = BALL*p/(1+p),BALL/np.cosh(y)/(1+p),BALL*np.tanh(y)/(1+p)
        a,b = coefficients(y,ux,uy)
        self.assertAlmostEqual(abs((z/(z*z+(x-ux)**2+(1j*t-uy)**2))**1.5-(a+b*p)**(-1.5)),0.,places=13)

    def test_derivative(self):
        calc = Horizon(.5,.02,source=12,order=16)
        p,h = .3,1e-4
        a,b,c = calc.jet(p-h),calc.jet(p),calc.jet(p+h)
        self.assertLess(abs((c[0]-a[0])/(2*h)-b[1])/abs(b[1]),1e-5)
        self.assertLess(abs((c[1]-a[1])/(2*h)-b[2])/abs(b[2]),1e-5)


if __name__ == '__main__':
    unittest.main()
