import json
import sys
import unittest
from pathlib import Path
import mpmath as mp
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_noise_derivatives import OUT, INDICES, delay_mp, delay_jacobian, calculate
from pulsar_sep_stage import ROOT,digest


class NoiseDerivativeTest(unittest.TestCase):
    def test_all_delay_derivatives(self):
        with mp.workdps(80):
            q=list(map(mp.mpf,['.003','4','.2','7','-.3','9','.6','2.7']))
            t=mp.mpf('1234')
            analytic=delay_jacobian(np.array([str(t)],dtype=np.longdouble),np.array(list(map(str,q)),dtype=np.longdouble))[0]
            for col,index in enumerate(INDICES):
                def fn(value):
                    changed=q.copy()
                    changed[index]=value
                    return delay_mp(t,changed)
                expected=mp.diff(fn,q[index])
                self.assertLess(abs(mp.mpf(str(analytic[col]))-expected),mp.mpf('1e-22'))
            changed=q.copy()
            changed[3]=123
            changed[5]=-456
            self.assertEqual(delay_mp(t,q),delay_mp(t,changed))

    def test_saved_result(self):
        saved=json.loads((OUT/'checks.json').read_text())
        for name,sha in saved['hashes'].items():
            self.assertEqual(digest(ROOT/name),sha)
        for name,sha in saved['outputs'].items():
            self.assertEqual(digest(OUT/name),sha)
        vectors,result=calculate()
        for key,value in result.items():
            self.assertEqual(saved[key],value)
        self.assertEqual(len(result['checks']),102)
        self.assertEqual(result['status'],'LOCAL_ANALYTIC_CHECK_PASSED')
        self.assertFalse(result['full_nuisance_qualification'])
        with np.load(OUT/'derivatives_us.npz',allow_pickle=False) as data:
            np.testing.assert_array_equal(data['derivatives'],np.asarray(vectors,dtype=np.float64))


if __name__=='__main__':
    unittest.main()
