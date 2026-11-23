import json
import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_covariance_v3 import OUT,analyze,blocks
from pulsar_sep_stage import ROOT,digest


class CovarianceV3Test(unittest.TestCase):
    def test_block_guard(self):
        x=np.ones(18)
        self.assertEqual(blocks(x,x),[0.,0.])
        y=x.copy();y[9:]*=1.01
        self.assertGreater(blocks(y,x)[1],.009)
        with self.assertRaises(ValueError):
            blocks(x,np.zeros(18))
        with self.assertRaises(ValueError):
            blocks(x,np.full(18,np.nan))

    def test_saved_native_covariance(self):
        saved=json.loads((OUT/'checks.json').read_text())
        self.assertEqual(saved['status'],'LOCAL_COVARIANCE_PASSED')
        self.assertEqual(len(saved['records']),7)
        self.assertTrue(all(r['returncode']==0 for r in saved['records']))
        for name,sha in saved['hashes'].items():
            self.assertEqual(digest(ROOT/name),sha)
        for name,sha in saved['outputs'].items():
            self.assertEqual(digest(OUT/name),sha)
        diagnostic=analyze()
        self.assertEqual(saved['diagnostic'],diagnostic)
        self.assertEqual(len(diagnostic['initial']),5)
        self.assertEqual(len(diagnostic['rhs']),340)


if __name__=='__main__':
    unittest.main()
