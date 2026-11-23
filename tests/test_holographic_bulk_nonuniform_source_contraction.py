import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_nonuniform_source_contraction as nonuniform


class NonuniformSourceTests(unittest.TestCase):
    def test_exact_metric_control(self):
        self.assertLess(nonuniform.finite_metric_control()['relative_error'], 1e-6)

    def test_contact_ledger(self):
        result = nonuniform.calculate((4, 129, 10., 16, 32))
        self.assertLess(abs(result['contact_total']), 1e-10)
        self.assertNotEqual(result['endpoint_finite'], 0.)
