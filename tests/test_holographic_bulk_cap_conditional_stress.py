import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_conditional_stress as stress


class ConditionalStressTests(unittest.TestCase):
    def test_conditional_and_metric_response(self):
        for seed in (71, 83, 97):
            result = stress.audit(seed)
            self.assertLess(result['conditional_error'], 1e-7)
            self.assertLess(result['metric_pairing_error'], 1e-5)
            self.assertGreater(result['omitted_mean_error'], 1e-3)

    def test_sewing_and_single_score(self):
        for seed in (71, 83, 97):
            result = stress.audit(seed)
            self.assertLess(result['unsourced_sewing_error'], 1e-12)
            self.assertLess(result['sewn_relative_error'], 1e-12)
            self.assertGreater(result['omitted_join_relative_error'], 1e-3)
            self.assertGreater(result['doubled_join_relative_error'], 1e-3)
