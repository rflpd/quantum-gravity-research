import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_noise_capture import OUT, SOURCE
from pulsar_sep_stage import ROOT, digest


class NoiseCaptureTest(unittest.TestCase):
    def test_capture_integrity(self):
        receipt = json.loads((OUT/'checks.json').read_text())
        self.assertEqual(receipt['status'], 'CAPTURED_IDENTICAL')
        self.assertEqual(len(receipt['records']), 7)
        self.assertTrue(all(r['returncode'] == 0 for r in receipt['records']))
        for name, sha in receipt['hashes'].items():
            self.assertEqual(digest(ROOT/name), sha)
        for name, sha in receipt['outputs'].items():
            self.assertEqual(digest(OUT/name), sha)
        baseline = (OUT/'zero/noise.tsv').read_text().splitlines()
        cases = list(OUT.glob('*/noise.tsv'))
        self.assertEqual(len(cases), 5)
        for path in cases:
            rows = path.read_text().splitlines()
            self.assertEqual(len(rows), 24957)
            self.assertEqual(rows[0], baseline[0])
            self.assertEqual(rows[0].split('\t')[-1], '1')
            for i in range(8):
                self.assertEqual(rows[i+1].split('\t')[:2], ['Q',str(i)])
                if i != 6:
                    self.assertEqual(rows[i+1], baseline[i+1])
            for i in range(12474):
                self.assertEqual(rows[9+i], baseline[9+i])
                self.assertEqual(rows[9+i].split('\t')[:2], ['B',str(i)])
                after = rows[12483+i].split('\t')
                self.assertEqual(after[:2], ['A',str(i)])
                self.assertEqual(after[3:], baseline[12483+i].split('\t')[3:])
            self.assertEqual(digest(path.parent/'residuals.tsv'), digest(SOURCE/path.parent.name/'residuals.tsv'))


if __name__ == '__main__':
    unittest.main()
