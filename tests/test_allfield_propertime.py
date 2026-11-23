"""Offline integrity and decision replay for the bounded integration receipt."""
import hashlib
import json
import unittest
from scripts import allfield_propertime as integration


class ProperTimeReceiptTest(unittest.TestCase):
    def test_hashes_and_decision_replay(self):
        payload = json.loads(integration.OUTPUT.read_text())
        for path, expected in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((integration.ROOT/path).read_bytes()).hexdigest(), expected, path)
        self.assertEqual(integration.summarize(payload['rows']), payload['checks'])
        self.assertTrue(all(row['pass'] for row in payload['checks']))
        self.assertEqual(len(payload['rows']), 6)
        self.assertEqual(payload['workers'], 6)


if __name__ == '__main__':
    unittest.main()
