import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_roundtrip_audit import OUT, audit


class ExportRoundtripTest(unittest.TestCase):
    def test_frozen_roundtrip(self):
        result = audit()
        self.assertEqual(result, json.loads((OUT / 'audit.json').read_text()))
        self.assertEqual(result['native_parameters'], 43)
        self.assertEqual(result['changed_native_parameters'], [])
        self.assertEqual(result['changed_parameter_file_fields'], {})
        self.assertTrue(result['residual_bytes_equal'])
        self.assertFalse(result['historical_export_state_recovered'])


if __name__ == '__main__':
    unittest.main()
