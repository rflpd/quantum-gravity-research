import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_messenger_tnf_phase import phase_difference


class PhaseDifferenceTests(unittest.TestCase):
    def test_fraction_survives_large_accumulation(self):
        self.assertEqual(phase_difference((2**31, 10, 0), (2**31, 10, 2**31)), .5)

    def test_low_word_rollover(self):
        self.assertEqual(phase_difference((25, 2**32-1, 2**31), (26, 0, 0)), .5)

    def test_reverse_difference(self):
        self.assertEqual(phase_difference((26, 0, 0), (25, 2**32-1, 2**31)), -.5)

    def test_invalid_components_rejected(self):
        for invalid in (-1, 2**32, .5):
            with self.assertRaises(ValueError):
                phase_difference((0, 0, 0), (0, invalid, 0))


if __name__ == "__main__":
    unittest.main()
