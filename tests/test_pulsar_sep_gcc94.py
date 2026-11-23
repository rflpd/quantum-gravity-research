import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_gcc94_link_run import OUT
from pulsar_sep_controls import compare


class CompilerControlTest(unittest.TestCase):
    def test_receipt_and_replay(self):
        result = json.loads((OUT / 'checks.json').read_text())
        self.assertEqual(result['status'], 'EVALUATED')
        for name, sha in result['outputs'].items():
            self.assertEqual(digest(OUT / name), sha)
        self.assertEqual(compare(OUT / 'residuals.tsv'), result['comparison'])
        self.assertEqual(digest(OUT / 'residuals.tsv'), digest(ROOT / 'data/derived/pulsar-sep-boost155-control-v1/residuals.tsv'))
        self.assertFalse(result['full_historical_environment'])
        self.assertTrue(result['comparison']['bat_coordinates_unchanged'])
        baseline = json.loads((ROOT / 'data/derived/pulsar-sep-baseline-v1/comparison.json').read_text())
        c = result['comparison']
        expected = (abs(c['chi2_difference_from_reference']) <= baseline['allowed_absolute_chi2_difference']
                    and c['whitened_difference_from_reference'] <= baseline['allowed_norm'])
        self.assertEqual(result['reproduction_pass'], expected)


if __name__ == '__main__':
    unittest.main()
