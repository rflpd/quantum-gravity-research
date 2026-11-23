import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_loop import CapWeight,tail_bound
from holographic_bulk_cap_radial import weight


class CapLoopTests(unittest.TestCase):
    def test_stable_weight(self):
        u = np.array([[.3,.6],[.8,-.4]])
        values = CapWeight((1.,.7),.16,source=16).values(u)
        expected = np.array([weight((1.,.7),v,.16,source=16) for v in u])
        np.testing.assert_allclose(values,expected,rtol=1e-12,atol=1e-15)

    def test_extreme_momentum(self):
        values = CapWeight((1.,.7),.16,source=12).values(np.array([[0.,1000.],[1000.,0.]]))
        self.assertTrue(np.all(np.isfinite(values)))

    def test_tail_decreases(self):
        a,b = tail_bound(.1,1.2,.08,100.),tail_bound(.1,1.2,.08,192.)
        self.assertTrue(all(0<y<x for x,y in zip(a,b)))


if __name__ == '__main__':
    unittest.main()
