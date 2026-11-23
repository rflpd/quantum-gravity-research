"""Offline source integrity and integrated-field convergence replay."""
import hashlib
import json
import unittest
from scripts import allfield_integrated_field as field


class IntegratedFieldReceiptTest(unittest.TestCase):
    def test_hashes_and_response_replay(self):
        payload = json.loads(field.OUTPUT.read_text())
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((field.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual(field.summarize(payload['rows']), payload['checks'])
        self.assertTrue(payload['checks']['pass'])
        self.assertEqual(len(payload['rows']), 50)
        self.assertEqual(payload['workers'], 32)


if __name__ == '__main__':
    unittest.main()
