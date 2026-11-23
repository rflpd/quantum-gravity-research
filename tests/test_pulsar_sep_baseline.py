import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_baseline_audit import audit, OUT


class BaselineComparison(unittest.TestCase):
    def test_replay_failed_reproduction(self):
        expected = json.loads((OUT/'comparison.json').read_text())
        result = audit()
        self.assertEqual(result, expected)
        self.assertFalse(result['reproduction_pass'])
        self.assertTrue(result['matched_order_time_frequency_errors'])
        self.assertGreater(abs(result['chi2_difference']), result['allowed_absolute_chi2_difference'])
        self.assertGreater(result['phase_aligned_difference_norm'], result['allowed_norm'])


if __name__ == '__main__':
    unittest.main()
