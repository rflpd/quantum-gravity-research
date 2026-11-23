import unittest
import sympy as s
import numpy as np
from scipy.integrate import quad
from scipy.special import i0e,i1e


class CapClockTests(unittest.TestCase):
    def test_angular_factor(self):
        for a in (.1,1.,10.):
            direct = quad(lambda t:np.cos(t)**2*np.exp(-a*np.sin(t)**2),-np.pi/2,np.pi/2,epsabs=1e-13)[0]
            self.assertAlmostEqual(direct,np.pi/2*(i0e(a/2)+i1e(a/2)),places=12)

    def test_tail_and_clock_factor(self):
        E,c,d,U = s.symbols('E c d U',positive=True)
        self.assertEqual(s.diff(s.exp(-2*c*E)/(2*E),c).subs(c,0),-1)
        tail = s.integrate(E**3*s.exp(-d*E),(E,U,s.oo))
        expected = s.exp(-d*U)*(U**3/d+3*U**2/d**2+6*U/d**3+6/d**4)
        self.assertEqual(s.simplify(tail-expected),0)


if __name__ == '__main__':
    unittest.main()
