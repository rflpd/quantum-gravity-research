import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_clock_history import ROOT, OUT, window, parse, clocks


class ClockHistory(unittest.TestCase):
    def test_window(self):
        rows = [(n, n*2) for n in range(6)]
        self.assertEqual(window(rows, 1.5, 3.5), rows[1:5])
        self.assertEqual(window(rows, 1, 3), rows[1:4])
        for invalid in ([], [(2, 0), (1, 0)], [(1, 0), (1, 2)]):
            with self.assertRaises(ValueError):
                window(invalid, 1, 3)
        with self.assertRaises(ValueError):
            window(rows, -1, 3)

    def test_receipt_replay(self):
        receipt = json.loads((OUT/'checks.json').read_text())
        self.assertEqual(len(receipt['files']), 5)
        for path, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(), digest)
        for record in receipt['files']:
            blob = (ROOT/record['path']).read_bytes()
            current = (clocks.OUT/('current-'+record['name'])).read_bytes()
            self.assertEqual(hashlib.sha256(blob).hexdigest(), record['sha256'])
            comparison = receipt['comparisons'][record['name']]
            self.assertEqual(hashlib.sha256(current).hexdigest(), comparison['current_sha256'])
            a, old = parse(blob.decode())
            b, new = parse(current.decode())
            self.assertEqual(a, b)
            self.assertEqual(window(old), window(new))
            self.assertEqual(len(window(old)), comparison['publication_node_count'])


if __name__ == '__main__':
    unittest.main()
