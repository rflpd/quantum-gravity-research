from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_compact_smearing_control as smearing


class SmearingTests(unittest.TestCase):
    def test_support(self):
        for value in smearing.bump(np.array([-.2,-.1,.1,.2]),.1):
            np.testing.assert_array_equal(value,0)

    def test_parity(self):
        a,b,c = smearing.bump(np.array([-.03,.03]),.1)
        self.assertEqual(a[0],a[1]); self.assertEqual(b[0],-b[1]); self.assertEqual(c[0],c[1])

    def test_derivatives(self):
        x,h = .027,1e-6
        a,b,c = smearing.bump(x,.1)
        left = smearing.bump(x-h,.1)[0]
        right = smearing.bump(x+h,.1)[0]
        self.assertAlmostEqual(float((right-left)/(2*h)),float(b),places=5)
        self.assertLess(abs(float((right-2*a+left)/h**2-c)),.01)

    def test_invalid_width(self):
        with self.assertRaises(ValueError):
            smearing.bump(0,0)


if __name__=='__main__':
    unittest.main()
