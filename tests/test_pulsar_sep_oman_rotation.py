import json
import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_oman_rotation import OUT,predict,compare,analyze
from pulsar_sep_stage import digest


class OmanRotationTest(unittest.TestCase):
    def test_synthetic_rotation(self):
        a=np.array([1.,-3.,2.])
        b=np.array([2.,4.,-1.])
        z=np.array([7.,2.,-8.])
        s=.026
        fn=lambda t:z+a*np.sin(t)+b*(-2*np.sin(t/2)**2)
        odd,even=predict(fn(s),fn(-s),z,s)
        np.testing.assert_allclose(z+odd+even,fn(s/2),atol=1e-14,rtol=0)
        np.testing.assert_allclose(z-odd+even,fn(-s/2),atol=1e-14,rtol=0)

    def test_quartic_and_zero_rejected(self):
        z=np.zeros(3)
        e=np.ones(3)
        odd,even=predict(e,e,z,.026)
        self.assertFalse(compare(even,e/16,e)['passed'])
        self.assertFalse(compare(z,z,e)['passed'])

    def test_saved_failure(self):
        saved=json.loads((OUT/'checks.json').read_text())
        result,vectors=analyze()
        for key,value in result.items():
            self.assertEqual(saved[key],value)
        self.assertEqual(result['status'],'FAILED')
        self.assertTrue(result['metrics']['odd']['passed'])
        self.assertFalse(result['metrics']['even']['passed'])
        self.assertFalse(result['full_nuisance_qualification'])
        for name,sha in saved['outputs'].items():
            self.assertEqual(digest(OUT/name),sha)
        with np.load(OUT/'vectors.npz',allow_pickle=False) as data:
            for name,v in vectors.items():
                np.testing.assert_array_equal(data[name],np.asarray(v,dtype=np.float64))


if __name__=='__main__':
    unittest.main()
