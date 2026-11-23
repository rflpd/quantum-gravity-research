import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_collar_gap as gap


class CollarGapTests(unittest.TestCase):
    def test_full_tensor(self):
        self.assertTrue(all(gap.symbolic().values()))

    def test_density_and_reflection(self):
        self.assertLess(gap.density_weights(32,64),1e-11)
        self.assertEqual(float(gap.plane_density(0.,0.)),0.)
        y=np.array([.3,.6,1.2])
        np.testing.assert_allclose(gap.plane_density(.1,y),gap.plane_density(.1,-y))
        self.assertGreater(float(np.max(gap.plane_density(.1,y))),0.)

    def test_finite_remainder_not_local(self):
        self.assertEqual(float(gap.plane_density(.2,0.)),0.)
        self.assertGreater(abs(gap.nonlocal_sigma(64,128)),1e-5)


if __name__=='__main__':
    unittest.main()
