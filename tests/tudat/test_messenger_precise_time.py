import sys
import unittest
from pathlib import Path

import numpy as np
from astropy.coordinates import EarthLocation
from astropy.time import Time
from tudatpy.dynamics import environment_setup as env

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from messenger_precise_time import load_adapter


class PreciseTimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.adapter, cls.manifest = load_adapter()
        files = [str(p) for p in sorted((ROOT / "data/raw/messenger-tracking-pilot/calib/ion").glob("*.txt"))]
        cls.table = cls.adapter.IonosphereTable(files, ["DSS-15", "DSS-34", "DSS-65"])
        cls.positions = env.ground_station.get_approximate_dsn_ground_station_positions()

    def test_station_conversion_against_astropy(self):
        for station, utc in (("DSS-34", "2015-01-06T07:00:00"), ("DSS-65", "2015-02-04T10:48:00"),
                             ("DSS-65", "2015-02-04T12:00:00"), ("DSS-15", "2015-02-04T20:00:00")):
            with self.subTest(station=station, utc=utc):
                time = Time(utc, scale="utc", location=EarthLocation.from_geocentric(*self.positions[station], unit="m"))
                tdb = ((time.tdb.jd1 - 2451545.) + time.tdb.jd2) * 86400
                expected = ((time.utc.jd1 - 2451545.) + time.utc.jd2) * 86400
                result = self.table.evaluate(station, tdb)
                self.assertLess(abs(result["utc_seconds_j2000"] - expected), 5e-7)
                self.assertTrue(np.isfinite(result["reference_correction_m"]))

    def test_actual_endpoint_correction_is_not_zero(self):
        position = self.positions["DSS-65"]
        time = Time("2015-02-04T10:48:00", scale="utc", location=EarthLocation.from_geocentric(*position, unit="m"))
        tdb = ((time.tdb.jd1 - 2451545.) + time.tdb.jd2) * 86400
        # Independent endpoint polynomial sum from the publisher's unmodified table.
        expected = sum([4.1537, -.0646, -.2817, .2557, .4346, .5709, -.1414, -.8447, -.0298, .2999])
        self.assertAlmostEqual(self.table.evaluate("DSS-65", tdb)["reference_correction_m"], expected, places=8)

    def test_true_gap_rejected(self):
        time = Time("2015-02-04T10:48:00.000500", scale="utc",
                    location=EarthLocation.from_geocentric(*self.positions["DSS-65"], unit="m"))
        tdb = ((time.tdb.jd1 - 2451545.) + time.tdb.jd2) * 86400
        with self.assertRaises(RuntimeError):
            self.table.evaluate("DSS-65", tdb)

    def test_roundoff_snap_is_not_gap_filling(self):
        end = 476318880.
        intervals = [(end-10, end), (end+.001, end+10)]
        self.assertEqual(self.adapter.covered_epoch(np.nextafter(end, np.inf), intervals), end)
        self.assertEqual(self.adapter.covered_epoch(end-1, intervals), end-1)
        for time in (end+.0001, end+.0005, end+11, float("nan")):
            with self.assertRaises(RuntimeError):
                self.adapter.covered_epoch(time, intervals)

    def test_unreviewed_dates_rejected(self):
        with self.assertRaises(RuntimeError):
            self.table.evaluate("DSS-65", 500000000.)

    def test_settings_compatible_with_installed_kernel(self):
        from tudatpy.estimation.observable_models_setup.light_time_corrections import LightTimeCorrectionSettings
        self.assertIsInstance(self.table.settings(), LightTimeCorrectionSettings)


if __name__ == "__main__":
    unittest.main()
