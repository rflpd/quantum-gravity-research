from pathlib import Path
import sys
import unittest
import numpy as np
from numpy.polynomial import chebyshev as ch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_causal_interpolation_control as interpolation


class InterpolationTests(unittest.TestCase):
    def test_polynomial_reconstruction_and_derivatives(self):
        nodes = ch.chebgauss(6)[0]
        t,x,y = np.meshgrid(nodes,nodes,nodes,indexing='ij')
        c = interpolation.coefficients(t*t+2*x*y+3*t)
        point = (.21,-.31,.44)
        self.assertAlmostEqual(interpolation.evaluate(c,point),point[0]**2+2*point[1]*point[2]+3*point[0])
        self.assertAlmostEqual(interpolation.evaluate(c,point,1),(2*point[0]+3)/.2)
        self.assertAlmostEqual(interpolation.evaluate(c,point,2),2/.2**2)

    def test_extrapolation_rejected(self):
        with self.assertRaises(ValueError):
            interpolation.evaluate(np.ones((3,3,3)),(1.1,0,0))

    def test_vectorized_recurrence(self):
        t,x,y = interpolation.CENTERS
        a = interpolation.fast_green(t,x,y,32,2)
        b = interpolation.causal.green(t,x,y,32,lambda z:interpolation.causal.potential(z,2))
        self.assertLess(abs(a-b),1e-12)


if __name__=='__main__':
    unittest.main()
