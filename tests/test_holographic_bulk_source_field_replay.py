import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_source_field_replay import json_types
from holographic_report_replay import verify


class SourceFieldReplayTests(unittest.TestCase):
    def test_json_wire_types(self):
        self.assertEqual(json_types({'configs':((80,20),),'point':(.2,2.4,.35)}),
            {'configs':[[80,20]],'point':[.2,2.4,.35]})

    def test_numeric_failure_not_hidden(self):
        with self.assertRaises(AssertionError):
            verify({'value':[1.]},json_types({'value':(1.01,)}))

    def test_provenance_failure_not_hidden(self):
        with self.assertRaises(AssertionError):
            verify({'provenance':{'script':'abc'}},
                json_types({'provenance':{'script':'def'}}))


if __name__ == '__main__':
    unittest.main()
