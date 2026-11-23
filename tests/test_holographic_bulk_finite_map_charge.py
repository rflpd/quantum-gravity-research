import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_finite_map_charge as charge


class FiniteMapChargeTests(unittest.TestCase):
    def test_full_tensor_and_area_calibration(self):
        _,row=charge.local(.7,32,64)
        self.assertLess(row['metric_error'],1e-10)
        self.assertLess(row['calibration_error'],1e-11)
        self.assertGreater(abs(row['time_jet']),1e-8)

    def test_noether_orientation(self):
        d=charge.fields(.7,32,64)
        q=charge.noether(d['g'],d['dg'],np.zeros(3),d['dK'])
        self.assertAlmostEqual(float(q@d['u']),.25,places=12)

    def test_reflection(self):
        a,_=charge.local(.7,32,64)
        b,_=charge.local(-.7,32,64)
        np.testing.assert_allclose(a,b,rtol=1e-10,atol=1e-14)


if __name__=='__main__': unittest.main()
