from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import massive_causal_diamond_control as causal


class CausalTests(unittest.TestCase):
    def test_tortoise_inverse(self):
        for r in (2.01,3.,4.,10.):
            self.assertAlmostEqual(float(causal.radius(causal.tortoise(r))),r,places=12)

    def test_causal_support(self):
        for t,x in ((-1,0),(1,2)):
            self.assertEqual(causal.green(t,x,0,16,lambda z: .16),0)

    def test_free_jump(self):
        self.assertEqual(causal.green(1,.5,0,16,lambda z: 0),.5)

    def test_invalid_grid(self):
        with self.assertRaises(ValueError):
            causal.green(1,0,0,1,lambda z: 0)


if __name__=='__main__':
    unittest.main()
