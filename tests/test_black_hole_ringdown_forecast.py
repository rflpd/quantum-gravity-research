import importlib.util
from pathlib import Path
import unittest

import numpy as np
from scipy.interpolate import PchipInterpolator

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("forecast", ROOT / "scripts/black_hole_ringdown_forecast.py")
forecast = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(forecast)


class ForecastTests(unittest.TestCase):
    def setUp(self):
        self.table = PchipInterpolator([0., .99], [[.4, -.1, .6, -.11], [.9, -.02, 1.4, -.03]])

    def test_mass_scalings(self):
        first = forecast.physical_modes(10, .5, self.table)
        second = forecast.physical_modes(20, .5, self.table)
        np.testing.assert_allclose(second[::2], first[::2] / 2)
        np.testing.assert_allclose(second[1::2], first[1::2] * 2)

    def test_solar_time_units(self):
        self.assertAlmostEqual(forecast.SOLAR_TIME, 4.92549095e-6, delta=1e-12)

    def test_invalid_parameters(self):
        for mass, spin in ((0, .1), (-1, .1), (1, -1), (1, 1), (float("nan"), .1)):
            with self.assertRaises(ValueError):
                forecast.physical_modes(mass, spin, self.table)

    def test_noiseless_refit(self):
        forecast.INTERPOLATOR = self.table
        truth = forecast.physical_modes(70, .7, self.table)
        fit = forecast.fit_gr(np.log(truth), np.array([.01, .02, .03, .06]), 2)
        self.assertLess(fit["chi2"], 1e-12)
        self.assertAlmostEqual(fit["mass_solar_fit"], 70, places=6)
        self.assertAlmostEqual(fit["spin_fit"], .7, places=6)


if __name__ == "__main__":
    unittest.main()
