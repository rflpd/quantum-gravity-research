import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_precision import audit,OUT


class PrecisionScale(unittest.TestCase):
    def test_replay(self):
        result=audit()
        self.assertEqual(result,json.loads((OUT/'checks.json').read_text()))
        self.assertEqual(result['max_recorded_turn'],94471261615)
        self.assertEqual(result['longdouble_mantissa_bits'],64)
        self.assertFalse(result['certified_error_bound'])
        self.assertFalse(result['irreducible_error_floor_established'])
        self.assertGreater(result['envelope_to_frozen_budget_ratio'],1)


if __name__=='__main__':
    unittest.main()
