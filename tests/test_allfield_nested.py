"""Preproduction contraction comparison; receipt replay after production."""
import hashlib
import json
import unittest
import mpmath as mp
from scripts import allfield_nested as nested


class NestedProjectionTest(unittest.TestCase):
    def test_projected_response_matches_full_tensor(self):
        with mp.workdps(50):
            d, v = nested.first.fixture()
            t = mp.mpf('0.7')
            for scale in map(mp.mpf, ('1e-6', '1')):
                field = nested.second.fixture(scale)[0]
                direct = nested.first.contract(nested.first.coefficient(field, d, t, 16), v)*mp.exp(-t)/t**3
                projected = nested.weighted_response(nested.prepare(field, d, v), t, 16)
                self.assertLess(abs(direct-projected)/max(1, abs(direct)), mp.mpf('1e-40'))


class NestedReceiptTest(unittest.TestCase):
    def test_hashes_and_decision_replay(self):
        payload = json.loads(nested.OUTPUT.read_text())
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((nested.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual(nested.summarize(payload['rows']), payload['checks'])
        self.assertTrue(all(row['pass'] for row in payload['checks']))
        self.assertEqual(len(payload['rows']), 8)


if __name__ == '__main__':
    unittest.main()
