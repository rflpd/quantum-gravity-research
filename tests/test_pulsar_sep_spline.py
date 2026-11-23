from decimal import Decimal
import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_spline_replay import OUT,audit,solve


class SplineReference(unittest.TestCase):
    def test_linear_exact(self):
        nodes=[(Decimal(i),Decimal(3*i+2)) for i in range(5)]
        for precision in (50,80):
            self.assertEqual(Decimal(solve(nodes,Decimal('1.25'),precision)),Decimal('5.75'))

    def test_capture_replay(self):
        result=audit()
        self.assertEqual(result,json.loads((OUT/'comparison.json').read_text()))
        self.assertEqual(len(result['cases']),3)
        self.assertTrue(all(row['full_window_equal'] for row in result['cases']))
        self.assertFalse(result['full_timing_model_validated'])
        self.assertFalse(result['upstream_node_accuracy_validated'])


if __name__=='__main__':
    unittest.main()
