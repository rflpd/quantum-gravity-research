import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_orbit_long_audit import OUT, analyze, audit


class LongOrbitDiagnosticTest(unittest.TestCase):
    def test_frozen_capture(self):
        result = audit()
        self.assertEqual(result['checkpoints'], 128)
        self.assertTrue(result['baseline_bytes_identical'])
        self.assertFalse(result['global_error_bound'])
        self.assertFalse(result['timing_residual_difference_computed'])
        self.assertFalse(result['discovery'])

    def test_reject_wrong_epoch(self):
        lines = (OUT / 'orbit.tsv').read_text().splitlines()
        row = lines[2].split('\t')
        row[3] = '0x0p+0'
        lines[2] = '\t'.join(row)
        with self.assertRaisesRegex(ValueError, 'time mismatch'):
            analyze(lines, (OUT / 'initial.tsv').read_text().splitlines())

    def test_reject_wrong_units(self):
        lines = (OUT / 'orbit.tsv').read_text().splitlines()
        row = lines[2].split('\t')
        row[6] = '1e6'
        lines[2] = '\t'.join(row)
        with self.assertRaisesRegex(ValueError, 'Unit conversion'):
            analyze(lines, (OUT / 'initial.tsv').read_text().splitlines())


if __name__ == '__main__':
    unittest.main()
