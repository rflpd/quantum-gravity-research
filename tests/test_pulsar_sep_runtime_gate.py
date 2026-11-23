import hashlib
import json
import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import pulsar_sep_runtime_gate as run


class RuntimeGateTest(unittest.TestCase):
    def test_sufficient_norm_bound(self):
        for chi2 in (0., 1., 15511.88625799468):
            bound = run.norm_budget(chi2, .02)
            self.assertAlmostEqual(2*math.sqrt(chi2)*bound+bound**2, .02, places=14)
            self.assertGreater(2*math.sqrt(chi2)*(2*bound)+(2*bound)**2, .02)
        for chi2, budget in ((-1, .02), (1, 0), (float('nan'), .02)):
            with self.assertRaises(ValueError):
                run.norm_budget(chi2, budget)

    def test_receipt_integrity_and_scope(self):
        receipt = json.loads(run.OUTPUT.read_text())
        self.assertFalse(receipt['independent_barycentric_replay'])
        self.assertFalse(receipt['full_row_identity_proven'])
        self.assertEqual(run.norm_budget(receipt['reference_chi2'], receipt['chosen_chi2_budget']),
                         receipt['sufficient_whitened_difference_norm'])
        for path, sha in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/path).read_bytes()).hexdigest(), sha)


if __name__ == '__main__':
    unittest.main()
