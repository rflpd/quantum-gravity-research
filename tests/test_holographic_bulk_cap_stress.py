import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_stress import leg,smeared,finite_difference_control


class CapStressTests(unittest.TestCase):
    def test_reflection_is_conjugate_not_modulus(self):
        ket = leg(.2,.3,.1,-.2,-.4)
        bra = leg(.2,.3,.1,-.2,.4)
        self.assertAlmostEqual(abs(bra-np.conj(ket)),0.,places=13)
        self.assertGreater(abs(ket**2-abs(ket)**2),1e-4)

    def test_null_metric_normalization(self):
        self.assertLess(finite_difference_control(),1e-5)

    def test_zero_heat(self):
        bx,by = np.array([.1]),np.array([-.4])
        np.testing.assert_allclose(smeared(.2,.3,.1,bx,by,0.,16),leg(.2,.3,.1,bx,by))


if __name__ == '__main__':
    unittest.main()
