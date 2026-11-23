import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_induced_bridge import radial_check,residual


class InducedBridgeTests(unittest.TestCase):
    def test_profile_independent_endpoint(self):
        for beta in (.5,3.):
            self.assertLess(radial_check(.8,1.7,beta,.07)['error'],1e-10)

    def test_nonlocal_scaling(self):
        a,_ = residual(.05,1.,128)
        b,_ = residual(.025,2.,128)
        self.assertAlmostEqual(b/a,8.,places=8)


if __name__ == '__main__':
    unittest.main()
