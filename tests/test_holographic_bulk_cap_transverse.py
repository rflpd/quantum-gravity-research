import sys
import unittest
from pathlib import Path

import numpy as np
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_heat_preparation import GAP
from holographic_bulk_cap_horizon import BALL


class CapTransverseTests(unittest.TestCase):
    def test_transverse_measure(self):
        p,R,Y = s.symbols('p R Y',positive=True)
        X = s.Matrix([R*p/(1+p),R/s.cosh(Y)/(1+p),R*s.tanh(Y)/(1+p)])
        k,v = X.diff(p),X.diff(Y)
        dot = lambda a,b:(-a[0]*b[0]+a[1]*b[1]+a[2]*b[2])/X[1]**2
        self.assertEqual(s.simplify(dot(v,v)-1),0)
        self.assertEqual(s.simplify(dot(k,v)),0)

    def test_chebyshev_measure(self):
        n = 24
        theta = np.pi*np.arange(1,n+1)/(n+1)
        self.assertAlmostEqual(float(np.sum(np.pi*np.sin(theta)**2/(n+1))),np.pi/2,places=14)

    def test_denominator_lower_bound_samples(self):
        ps = min(1.,GAP**2/(8*BALL**2))
        c = min(GAP**2/(8*(1+ps)),BALL*GAP*ps/(1+ps))
        for y in (0.,2.,8.):
            x0 = BALL*np.tanh(y)
            for ux in (-2.,0.,2.):
                for uy in (-GAP/2,-1.,-3.):
                    A = BALL**2-2*x0*ux+ux*ux+uy*uy
                    B = ux*ux+uy*uy-BALL**2-2j*BALL*uy
                    for p in (0.,ps/2,ps,1.,100.):
                        self.assertGreaterEqual(abs(A+p*B),c*(1+p))


if __name__ == '__main__':
    unittest.main()
