import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from physics_reach_screen import length_for_fraction


class ReachScreenTests(unittest.TestCase):
    def test_inverse_power_scaling(self):
        for power in (4, 6):
            length = length_for_fraction(100000., .01, power)
            self.assertAlmostEqual((length / 100000.)**power, .01)

    def test_radius_scaling(self):
        self.assertAlmostEqual(length_for_fraction(200000., .03, 4),
                               2 * length_for_fraction(100000., .03, 4))

    def test_invalid_inputs(self):
        for args in ((0, 1, 4), (1, -1, 4), (1, 1, 0), (math.nan, 1, 4), (1, math.inf, 4)):
            with self.assertRaises(ValueError):
                length_for_fraction(*args)


if __name__ == "__main__":
    unittest.main()
