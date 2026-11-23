import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_induced_tensor import algebra,intrinsic,shear_control


class InducedTensorTests(unittest.TestCase):
    def test_general_endpoint(self):
        self.assertTrue(all(algebra().values()))

    def test_longitudinal_is_identity_only(self):
        ell = .2
        self.assertAlmostEqual(intrinsic(ell,1.3,'LL'),1/(8*np.sqrt(np.pi)*ell**3),places=9)

    def test_shear_is_odd(self):
        self.assertLess(abs(shear_control(.8,.3)),1e-12)


if __name__ == '__main__':
    unittest.main()
