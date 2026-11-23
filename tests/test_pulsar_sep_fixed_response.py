import csv
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_fixed_response import OUT, BASE, analyze
from pulsar_sep_stage import digest


class FixedResponseTest(unittest.TestCase):
    def test_fixed_integer_turns(self):
        with BASE.open() as stream:
            expected = [int(r['turn']) for r in csv.DictReader(stream, delimiter='\t')]
        supplied = [int(x) for x in (OUT / 'turns.txt').read_text().splitlines()]
        self.assertEqual(supplied, expected)

    def test_frozen_response(self):
        result = json.loads((OUT / 'checks.json').read_text())
        self.assertEqual(result['status'], 'EVALUATED')
        for name, sha in result['outputs'].items():
            self.assertEqual(digest(OUT / name), sha)
        self.assertEqual(analyze(), result['diagnostic'])
        self.assertTrue(result['diagnostic']['zero_matches_frozen_bytes'])
        self.assertFalse(result['diagnostic']['uncertainty_or_detection_claim'])


if __name__ == '__main__':
    unittest.main()
