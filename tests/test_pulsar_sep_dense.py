import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_dense_control import SRC, patch_source
from pulsar_sep_dense_audit import audit


class DenseControlTest(unittest.TestCase):
    def test_patch_scope(self):
        original = (SRC / 'AllTheories3Bodies.cpp').read_text()
        guarded = patch_source(original, False)
        self.assertNotIn('interv.second > tpos[tn] and tn < nt', guarded)
        self.assertNotIn('interv.second > tneg[tn] and tn >= 0', guarded)
        self.assertEqual(guarded.count('Stepper stepper(tolint, tolint, 1. ,1., true);'), 2)
        alternate = patch_source(original, True)
        self.assertEqual(alternate.count('auto stepper = make_dense_output('), 2)

    def test_ambiguous_patch_rejected(self):
        with self.assertRaises(ValueError):
            patch_source('', True)

    def test_frozen_control(self):
        result = audit()
        self.assertTrue(result['cases']['guarded-bs']['residual_bytes_identical_to_baseline'])
        self.assertFalse(result['alternate_is_certified_reference'])
        self.assertFalse(result['selected_by_fit'])
        self.assertFalse(result['discovery'])


if __name__ == '__main__':
    unittest.main()
