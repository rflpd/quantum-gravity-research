"""Offline source/input integrity and curved Green-identity replay."""
import hashlib
import json
import unittest
from scripts import allfield_current_divergence as divergence


class AllFieldDivergenceReceiptTest(unittest.TestCase):
    def test_hashes_and_bulk_identity_replay(self):
        prior = divergence.verified_input()
        result = json.loads(divergence.OUTPUT.read_text())
        for name, digest in result['hashes'].items():
            self.assertEqual(hashlib.sha256((divergence.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual(divergence.summarize(prior['rows'], result['rows']), result['checks'])
        self.assertTrue(result['checks']['pass'])
        self.assertEqual(len(result['rows']), 41)
        self.assertEqual(result['workers'], 32)


if __name__ == '__main__':
    unittest.main()
