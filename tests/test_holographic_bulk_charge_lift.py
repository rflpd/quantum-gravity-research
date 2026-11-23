import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_charge_lift import envelope_checks,einstein_checks,cutoff_checks


class ChargeLiftTests(unittest.TestCase):
    def test_lift_invariance_and_false_zero(self):
        checks,example = envelope_checks()
        self.assertTrue(all(checks.values()))
        self.assertEqual(example['envelope_component'],0.)
        self.assertNotEqual(example['physical_component'],0.)

    def test_inner_face_negative_control(self):
        self.assertTrue(all(einstein_checks().values()))

    def test_cutoff_mixed_component(self):
        self.assertTrue(all(cutoff_checks().values()))


if __name__ == '__main__':
    unittest.main()
