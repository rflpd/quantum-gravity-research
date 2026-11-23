"""Complete-node, source-hash and integrated-current decision replay."""
import hashlib
import json
import unittest
from scripts import allfield_integrated_current as current
from scripts import allfield_propertime as proper


class IntegratedCurrentReceiptTest(unittest.TestCase):
    def test_complete_receipt_and_replay(self):
        payload = json.loads(current.OUTPUT.read_text())
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((current.ROOT/name).read_bytes()).hexdigest(), digest, name)
        # PANELS is imported from the earlier, independently frozen integration.
        old = json.loads(proper.OUTPUT.read_text())
        path = 'scripts/allfield_propertime.py'
        self.assertEqual(hashlib.sha256((current.ROOT/path).read_bytes()).hexdigest(), old['hashes'][path])
        expected = current.tasks()
        self.assertEqual([r['spec'] for r in payload['rows']], expected)
        saved = [json.loads(line) for line in current.CHECKPOINT.read_text().splitlines()]
        self.assertEqual(sorted(saved, key=lambda r: r['spec']['id']), payload['rows'])
        self.assertEqual(current.summarize(payload['rows']), payload['checks'])
        self.assertTrue(payload['checks']['pass'])
        self.assertEqual(len(payload['rows']), 276)
        self.assertEqual(payload['workers'], 32)


if __name__ == '__main__':
    unittest.main()
