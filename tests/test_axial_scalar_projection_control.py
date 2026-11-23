from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import axial_scalar_projection_control as angular


class AngularTests(unittest.TestCase):
    def test_explicit_nonzero_pair(self):
        self.assertAlmostEqual(abs(angular.coefficient(1,1,2,-1)-1j*np.sqrt(3/(8*np.pi))),0)

    def test_s_wave_and_same_ell_vanish(self):
        for ell in range(5):
            for m in range(-ell,ell+1):
                self.assertEqual(angular.coefficient(0,0,ell,m),0)
                self.assertEqual(angular.coefficient(ell,m,ell,-m),0)

    def test_exchange(self):
        self.assertEqual(angular.coefficient(1,1,2,-1),-angular.coefficient(2,-1,1,1))

    def test_invalid_indices(self):
        with self.assertRaises(ValueError):
            angular.coefficient(1,2,2,-2)


if __name__=='__main__':
    unittest.main()
