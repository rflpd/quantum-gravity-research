import sys
import unittest
from datetime import datetime
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_messenger_media_boundary import compare_arrays, diagnostic_extended_interval, ion_intervals, parse_dsn_date


class MediaBoundaryTests(unittest.TestCase):
    def test_date_precision(self):
        self.assertEqual(parse_dsn_date("15/02/04,10:48"), datetime(2015, 2, 4, 10, 48))
        self.assertEqual(parse_dsn_date("15/02/04,10:48:00"), datetime(2015, 2, 4, 10, 48))
        self.assertEqual(parse_dsn_date("15/02/04,10:48:00.001").microsecond, 1000)

    def test_millisecond_gap_preserved(self):
        entries = ion_intervals("FROM(15/02/04,08:58:00.001)TO(15/02/04,10:48)DSN(C60)SCID(236).\n"
                                "FROM(15/02/04,10:48:00.001)TO(15/02/04,12:38)DSN(C60)SCID(236). # comment")
        self.assertEqual((entries[1]["start"] - entries[0]["stop"]).total_seconds(), .001)
        self.assertEqual(entries[1]["line"], 2)
        self.assertEqual(entries[0]["station"], "C60")

    def test_bad_or_reversed_intervals_rejected(self):
        for text in ("FROM(bad)TO(15/02/04,10:48)DSN(C60)SCID(236).",
                     "FROM(15/02/04,12:00)TO(15/02/04,10:48)DSN(C60)SCID(236).",
                     "FROM(15/02/04,08:58)TO(15/02/04,10:48)DSN(C60)SCID(236)UNKNOWN.", "# no intervals"):
            with self.assertRaises(ValueError):
                ion_intervals(text)

    def test_diagnostic_is_explicit_and_narrow(self):
        original = "FROM(15/02/04,08:58:00.001)TO(15/02/04,10:48)DSN(C60)SCID(236)."
        self.assertEqual((ion_intervals(diagnostic_extended_interval(original))[0]["stop"] -
                          ion_intervals(original)[0]["stop"]).total_seconds(), .001)
        with self.assertRaises(ValueError):
            diagnostic_extended_interval(original + "\n" + original)

    def test_comparison_requires_identical_observations(self):
        before = np.array([(10., 20., 1., .5)], dtype=[("tdb_seconds_j2000", "f8"), ("observed_hz", "f8"),
                                                     ("link_id", "f8"), ("residual_hz", "f8")])
        after = before.copy()
        after["residual_hz"] = .25
        self.assertEqual(compare_arrays(before, after)[0], -.25)
        for field in ("tdb_seconds_j2000", "observed_hz", "link_id"):
            wrong = after.copy()
            wrong[field] += 1
            with self.assertRaises(ValueError):
                compare_arrays(before, wrong)
        after["residual_hz"] = np.nan
        with self.assertRaises(ValueError):
            compare_arrays(before, after)


if __name__ == "__main__":
    unittest.main()
