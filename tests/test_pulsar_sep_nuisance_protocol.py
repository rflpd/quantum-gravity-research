import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_nuisance_protocol import OUT, fitted_rows, protocol
from pulsar_sep_stage import ROOT, digest


class NuisanceProtocolTest(unittest.TestCase):
    def test_frozen_contract(self):
        saved = json.loads((OUT / 'protocol.json').read_text())
        for name, sha in saved.pop('source_hashes').items():
            self.assertEqual(digest(ROOT / name), sha)
        self.assertEqual(saved, protocol())
        self.assertEqual(saved['evaluations'], 1+27*2*2)
        self.assertEqual(len([r for r in saved['parameters'] if r['name'].startswith('quadrupole')]), 6)
        self.assertFalse(saved['fit_data_or_mismatch'])

    def test_duplicate_guard(self):
        with self.assertRaises(ValueError):
            fitted_rows('x 0 1 1\nx 0 1 1\n')


if __name__ == '__main__':
    unittest.main()
