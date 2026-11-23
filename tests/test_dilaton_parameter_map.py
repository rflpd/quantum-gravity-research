import importlib.util
import math
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / "scripts/dilaton_parameter_map.py"
spec = importlib.util.spec_from_file_location("dilaton_parameter_map", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
parameters = module.linear_dilaton_parameters


class DilatonMapTests(unittest.TestCase):
    def test_gr_limit(self):
        self.assertTrue(all(v == 0 for v in parameters(0, 0, 0).values()))

    def test_global_sign_degeneracy(self):
        self.assertEqual(parameters(.01, -.02, .03), parameters(-.01, .02, -.03))

    def test_universal_gamma_and_linear_beta(self):
        p = parameters(.1, 0, 0)
        self.assertAlmostEqual(p["gamma_minus_one"] + 1, (1 - .1**2) / (1 + .1**2))
        self.assertEqual(p["beta_minus_one"], 0)
        self.assertEqual(p["delta_T"], 0)

    def test_zero_universal_coupling_does_not_remove_composition_terms(self):
        p = parameters(0, .01, -.02)
        self.assertEqual(p["gamma_minus_one"], 0)
        self.assertAlmostEqual(p["delta_TG"], -.0002)

    def test_quadratic_response_is_not_zero_information(self):
        h = 1e-5
        plus, minus = parameters(h, 0, 0), parameters(-h, 0, 0)
        self.assertEqual((plus["gamma_minus_one"] - minus["gamma_minus_one"]) / (2*h), 0)
        self.assertAlmostEqual((plus["gamma_minus_one"] + minus["gamma_minus_one"]) / h**2, -4, places=7)

    def test_invalid_inputs(self):
        for value in (math.nan, math.inf, -math.inf, 2):
            with self.assertRaises(ValueError):
                parameters(value, 0, 0)


if __name__ == "__main__":
    unittest.main()
