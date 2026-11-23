import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_charge_bridge import halfspace, direct_halfspace, symbolic_checks


class ChargeBridgeTests(unittest.TestCase):
    def test_geometry_and_primitive(self):
        self.assertTrue(all(symbolic_checks().values()))

    def test_independent_quadrature(self):
        for w,a in ((.02,.3),(.08,.6),(.08,1.2)):
            self.assertAlmostEqual(direct_halfspace(w,a)/halfspace(w,a),1.,places=10)

    def test_sign_change(self):
        self.assertLess(halfspace(.1,.3),0)
        self.assertAlmostEqual(halfspace(.6,.3),0,places=12)
        self.assertGreater(halfspace(.8,.3),0)


if __name__ == '__main__':
    unittest.main()
