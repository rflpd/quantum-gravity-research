from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_messenger_doppler_roundoff import ulp_difference


class DopplerRoundoffTests(unittest.TestCase):
    def test_round_trip_step(self):
        self.assertEqual(np.spacing(669.), 2.0 ** -43)
        self.assertEqual(ulp_difference(669., np.nextafter(669., np.inf)), 1)

    def test_leg_and_round_trip_have_different_resolution(self):
        self.assertEqual(np.spacing(334.5), np.spacing(669.) / 2)

    def test_roundtrip_decimal_preserves_double(self):
        before = 334.5051362832008
        after = np.nextafter(before, np.inf)
        self.assertEqual(ulp_difference(format(before, ".17g"), format(after, ".17g")), 1)

    def test_no_change(self):
        self.assertEqual(ulp_difference("334.5", "334.5"), 0)


if __name__ == "__main__":
    unittest.main()
