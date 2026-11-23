import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import audit_holographic_quench_replay as audit


class ReplayTests(unittest.TestCase):
    def test_tuple_list_only(self):
        self.assertEqual(audit.differences({'x': (1., 2.)}, {'x': [1., 2.]}),
                         [dict(path='/x', kind='type', left='tuple', right='list')])
        self.assertEqual(audit.json_roundtrip({'x': (1., 2.)}), {'x': [1., 2.]})

    def test_changed_number_is_not_hidden(self):
        fresh, saved = {'x': (1., 2.)}, {'x': [1., 2.000000000000001]}
        self.assertNotEqual(audit.json_roundtrip(fresh), saved)
        self.assertEqual(audit.differences(fresh, saved)[1]['kind'], 'value')

    def test_missing_and_length_are_not_hidden(self):
        self.assertEqual(audit.differences({'x': 1}, {})[0]['kind'], 'missing')
        self.assertEqual(audit.differences([1], [1, 2])[0]['kind'], 'length')

    def test_nan_cannot_be_serialized(self):
        with self.assertRaises(ValueError):
            audit.json_roundtrip({'x': float('nan')})

    def test_frozen_report_pins(self):
        for path, expected in audit.PINS.items():
            self.assertEqual(audit.quench.source.sha(audit.ROOT/path), expected)
        report = json.loads(audit.quench.OUT.read_text())
        self.assertTrue(report['all_checks_pass'])


if __name__ == '__main__':
    unittest.main()
