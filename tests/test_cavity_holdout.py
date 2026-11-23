import hashlib
import json
from pathlib import Path
import unittest
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


class HoldoutTest(unittest.TestCase):
    def test_integrity_and_disjoint_times(self):
        folder = ROOT/'data/raw/cavity-holdout-v1'
        receipt = json.loads((folder/'receipt.json').read_text())
        self.assertEqual(len(receipt['files']),3)
        previous_end = -1
        for row in receipt['files']:
            body = (folder/row['key']).read_bytes()
            self.assertEqual(hashlib.sha256(body).hexdigest(),row['sha256'])
            self.assertEqual('md5:'+hashlib.md5(body).hexdigest(),row['repository_checksum'])
            self.assertEqual(len(body),row['bytes'])
            y = np.loadtxt(folder/row['key'])
            self.assertTrue(np.isfinite(y).all())
            self.assertEqual(len(y),row['end_s_inclusive']-row['start_s']+1)
            self.assertEqual(np.count_nonzero(y),row['valid_nonzero'])
            self.assertGreater(row['start_s'],previous_end)
            self.assertLess(row['end_s_inclusive'],833000)
            previous_end = row['end_s_inclusive']


if __name__=='__main__':
    unittest.main()
