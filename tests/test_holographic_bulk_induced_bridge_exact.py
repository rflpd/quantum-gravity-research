import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_induced_bridge_exact import exact


class ExactInducedBridgeTests(unittest.TestCase):
    def test_zero_heat_and_momentum(self):
        self.assertAlmostEqual(exact(0,2.),3*8/256,places=14)
        self.assertEqual(exact(.1,0.),0.)

    def test_error_bound(self):
        for ell in (.03,.2):
            error = 3/256-exact(ell,1.)
            self.assertGreaterEqual(error,0.)
            self.assertLessEqual(error,5*ell**2/2048)

    def test_cutoff_class(self):
        self.assertLess(abs(exact(.01,1.,'rational')/(3/256)-1),.001)


if __name__ == '__main__':
    unittest.main()
