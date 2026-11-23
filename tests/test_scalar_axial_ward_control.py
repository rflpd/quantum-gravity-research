from pathlib import Path
import sys
import unittest
import numpy as np
from numpy.polynomial.legendre import leggauss
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_axial_ward_control as ward


class WardTests(unittest.TestCase):
    def test_generic_identity(self):
        self.assertEqual(ward.symbolic_identity(),'0')

    def test_tensor_norm(self):
        x,w = leggauss(12)
        norm = (15/(8*np.pi))*np.pi*np.sum(w*(1-x*x)**2)
        self.assertAlmostEqual(norm,2,places=13)

    def test_tensor_projection(self):
        for mi in (-1,1):
            expected = -2*ward.coefficient(1,mi,2,-mi)
            self.assertLess(abs(ward.angular_tensor(1,mi,2,-mi)-expected),1e-12)


if __name__=='__main__':
    unittest.main()
