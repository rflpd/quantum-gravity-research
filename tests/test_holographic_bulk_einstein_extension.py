import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_einstein_extension import algebra, actual


class EinsteinExtensionTests(unittest.TestCase):
    def test_linear_rewrite_and_vacuum_control(self):
        checks,_,_ = algebra()
        self.assertTrue(all(checks.values()))

    def test_kernel_homogeneity(self):
        _,_,kernel = algebra()
        self.assertAlmostEqual(kernel(.4,.2,.3)/kernel(.8,.4,.6),64.,places=10)

    def test_actual_source_is_not_vacuum(self):
        value = actual(.16,48)
        self.assertTrue(np.isfinite(value))
        self.assertGreater(abs(value),1e-8)


if __name__ == '__main__':
    unittest.main()
