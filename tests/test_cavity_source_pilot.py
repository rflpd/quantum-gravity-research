import hashlib
import json
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/cavity-source-pilot-v1'


class CavitySourceTest(unittest.TestCase):
    def test_source_integrity(self):
        receipt = json.loads((OUT / 'receipt.json').read_text())
        body = (ROOT / receipt['file']['path']).read_bytes()
        self.assertEqual(len(body), receipt['file']['bytes'])
        self.assertEqual(hashlib.sha256(body).hexdigest(), receipt['file']['sha256'])
        self.assertEqual('md5:' + hashlib.md5(body).hexdigest(),
                         receipt['file']['repository_checksum'])
        self.assertEqual(hashlib.sha256((OUT / 'record.json').read_bytes()).hexdigest(),
                         receipt['metadata']['sha256'])

    def test_layout_and_missing_sample_semantics(self):
        values = np.loadtxt(OUT / '833000_s_874000_s_data_for_fig_2.txt')
        self.assertEqual(values.shape, (41001,))
        self.assertTrue(np.isfinite(values).all())
        # Preserve the original clock grid when masking archive-defined glitches.
        valid = values != 0
        times = 833000 + np.arange(values.size)
        self.assertEqual(times[-1], 874000)
        self.assertGreater(np.count_nonzero(~valid), 0)
        self.assertGreater(np.max(np.diff(times[valid])), 1)
        print(f'Archive samples: {values.size}; valid: {valid.sum()}; '
              f'invalid zeros: {(~valid).sum()}; '
              f'largest valid-sample separation: {np.max(np.diff(times[valid]))} s')


if __name__ == '__main__':
    unittest.main()
