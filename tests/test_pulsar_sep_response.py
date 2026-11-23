import json
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_response import OUT, analyze, change_sep, summarize
from pulsar_sep_stage import digest


class SEPResponseTest(unittest.TestCase):
    def test_change_only_value(self):
        self.assertEqual(change_sep('other 4\nSEP_D 0 1e-6 0\n', '-1e-6'),
                         'other 4\nSEP_D -1e-6 1e-6 0\n')
        with self.assertRaises(ValueError):
            change_sep('SEP_D 0 1e-6 1\n', '1e-6')

    def test_symmetric_arithmetic(self):
        zero = np.zeros(2)
        odd = np.array([3., 4.])
        result = summarize(odd, -odd, zero, np.array([0., 2.]), np.ones(2))
        self.assertEqual(result['odd_response_norm'], 5.)
        self.assertEqual(result['even_response_norm'], 0.)
        self.assertEqual(result['mismatch_to_odd_norm_ratio'], .4)
        self.assertFalse(result['uncertainty_or_detection_claim'])

    def test_frozen_diagnostic(self):
        receipt = json.loads((OUT / 'checks.json').read_text())
        self.assertEqual(receipt['status'], 'FAILED')
        for name, sha in receipt['outputs'].items():
            self.assertEqual(digest(OUT / name), sha)
        with self.assertRaisesRegex(ValueError, 'changed: turn'):
            analyze()


if __name__ == '__main__':
    unittest.main()
