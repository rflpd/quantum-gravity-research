"""Offline integrity and current-Hessian decision replay."""
import hashlib
import json
import unittest
from scripts import allfield_mixed_current as current


class AllFieldMixedReceiptTest(unittest.TestCase):
    def test_hashes_and_current_comparison_replay(self):
        payload = json.loads(current.OUTPUT.read_text())
        for name, expected in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((current.ROOT/name).read_bytes()).hexdigest(), expected, name)
        self.assertEqual(current.summarize(payload['rows']), payload['checks'])
        self.assertTrue(payload['checks']['pass'])
        self.assertEqual(len(payload['rows']), 31)
        self.assertEqual(payload['workers'], 31)


if __name__ == '__main__':
    unittest.main()
