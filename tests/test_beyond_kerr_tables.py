import hashlib
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_beyond_kerr_tables import coefficients, compare, numeric_table, report_bin, shifts, verify_blob


class TheoryTableChecks(unittest.TestCase):
    def test_blob_framing_and_corruption(self):
        payload = b"test\n"
        blob = hashlib.sha1(b"blob 5\0" + payload).hexdigest()
        verify_blob(payload, 5, blob)
        for bad, size in ((b"best\n", 5), (payload, 4)):
            with self.assertRaises(ValueError):
                verify_blob(bad, size, blob)

    def test_coefficient_order(self):
        np.testing.assert_array_equal(coefficients(b"0 1 -2\n1 3 4\n"), [1 - 2j, 3 + 4j])
        for bad in (b"1 1 1", b"0 1 1\n2 1 1", b"0.5 1 1", b"0 1 1\n0 1 1"):
            with self.assertRaises(ValueError):
                coefficients(bad)

    def test_numeric_input_rejection(self):
        for bad in (b"0 1", b"0 nan 2", b"0 inf 2", b"x y z"):
            with self.assertRaises(ValueError):
                numeric_table(bad, 3)

    def test_grid_and_signed_errors(self):
        table = shifts(b"0 1 2 -3 4\n0.5 2 3 4 -5")
        np.testing.assert_array_equal(table[:, 3:], [[-3, 4], [4, -5]])
        for spin in ("-0.1", "1", "0"):
            with self.assertRaises(ValueError):
                shifts(f"0 1 2 3 4\n{spin} 1 2 3 4".encode())

    def test_horner_against_analytic_polynomial(self):
        table = shifts(b"0 1 2 -3 4\n0.5 3 4 4 -5")
        predicted, difference, spin_difference, error = compare(np.array([1 + 2j, 4 + 4j]), table)
        np.testing.assert_array_equal(predicted, [1 + 2j, 3 + 4j])
        np.testing.assert_array_equal(difference, [0, 0])
        np.testing.assert_array_equal(spin_difference, [-3 + 4j, 4 - 5j])
        self.assertEqual(error, 0)

    def test_descriptive_bin_normalization(self):
        table = shifts(b"0 3 4 -3 4\n0.5 6 8 0 -10")
        values = report_bin(table, np.array([.3 + .4j, .6 + .8j]), table[:, 3] + 1j * table[:, 4], .5)
        self.assertEqual(values["rows"], 2)
        self.assertAlmostEqual(values["max_relative_complex_fit_residual"], .1)
        self.assertAlmostEqual(values["max_relative_complex_spin_order_difference"], 1)

    def test_empty_and_zero_denominator_rejected(self):
        table = shifts(b"0.5 0 0 0 0")
        for ceiling in (0, .5):
            with self.assertRaises(ValueError):
                report_bin(table, np.array([0j]), np.array([0j]), ceiling)


if __name__ == "__main__":
    unittest.main()
