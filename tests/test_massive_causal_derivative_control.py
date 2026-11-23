from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import massive_causal_derivative_control as derivative


class DerivativeTests(unittest.TestCase):
    def test_polynomial_stencil(self):
        t,h = 2.,.01
        values = [(t+k*h)**4 for k in (-2,-1,0,1,2)]
        np.testing.assert_allclose(derivative.stencil(values,h),[4*t**3,12*t*t],rtol=1e-10)

    def test_zero_potential(self):
        np.testing.assert_array_equal(derivative.exact(0,3,2),[0,0])

    def test_characteristic_rejected(self):
        with self.assertRaises(ValueError):
            derivative.exact(.4,2,2)
        with self.assertRaises(ValueError):
            derivative.job(('constant',.4,16,.4))


if __name__=='__main__':
    unittest.main()
