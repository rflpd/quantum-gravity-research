import json
from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_einstein_replay import integral,audit,OUT


class EinsteinIntegral(unittest.TestCase):
    def test_linear_analytic(self):
        x=np.array([0,1,2,3,4],dtype=np.longdouble)
        t0=np.longdouble('1.25')
        expected=1.5*(x*x-t0*t0)+2*(x-t0)
        np.testing.assert_array_equal(integral(x,3*x+2,np.zeros_like(x),t0),expected)
        with self.assertRaises(ValueError):
            integral(x,3*x+2,np.zeros_like(x),np.longdouble(5))

    def test_capture_replay(self):
        result=audit()
        self.assertEqual(result,json.loads((OUT/'comparison.json').read_text()))
        self.assertEqual(result['nodes'],458938)
        self.assertFalse(result['independently_recomputed_orbit'])


if __name__=='__main__':
    unittest.main()
