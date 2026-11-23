import copy
import json
import math
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from geometry_bridge_nonuniqueness import (
    CONFIG, charge_pair, coupling_from_ratio, einstein_branch, flux_factors,
    matched_model, maximally_symmetric_tensors, run_checks,
    sphere_integral_subtracted, sphere_integral_subtracted_exact,
    sphere_prefactor, verify_dependencies,
)


class NonuniquenessChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(CONFIG.read_text())
        cls.numerics = cls.config["numerics"]

    def test_einstein_limit_and_small_coupling_stability(self):
        self.assertEqual(einstein_branch(0), (1, 1))
        self.assertAlmostEqual(einstein_branch(1e-14)[0], 1+1e-14, places=15)
        model = matched_model(0, 2, 100)
        self.assertAlmostEqual(model["a"], model["c"])
        self.assertEqual(model["t2"], 0)
        self.assertEqual(model["bare_radius"], 2)

    def test_vacuum_root_and_kinetic_polynomial_derivative(self):
        for coupling in (-.15, 0., .01, .09):
            root, kinetic = einstein_branch(coupling)
            self.assertAlmostEqual(1-root+coupling*root**2, 0)
            self.assertAlmostEqual(kinetic, 1-2*coupling*root)
            self.assertGreater(kinetic, 0)

    def test_invalid_inputs_and_degenerate_root(self):
        for value in (.25, .26, float("nan"), float("inf"), True):
            with self.assertRaises(ValueError):
                einstein_branch(value)
        for value in (0, -1, float("nan"), True):
            with self.assertRaises(ValueError):
                matched_model(.05, value, 100)
            with self.assertRaises(ValueError):
                matched_model(.05, 1, value)
        for value in (3, 4, True, float("nan")):
            with self.assertRaises(ValueError):
                coupling_from_ratio(value)

    def test_matched_linear_response_does_not_match_entropy(self):
        einstein = matched_model(0, 1, 100)
        gb = matched_model(.05, 1, 100)
        for key in ("effective_radius", "c", "C_T", "kinetic_over_ellP_cubed"):
            self.assertAlmostEqual(einstein[key], gb[key])
        self.assertAlmostEqual(gb["a_over_c"], 3-math.sqrt(5))
        self.assertNotAlmostEqual(einstein["a"], gb["a"])

    def test_radius_and_c_scaling(self):
        small = matched_model(.05, 1, 100)
        large = matched_model(.05, 2, 1000)
        self.assertAlmostEqual(large["a"], 10*small["a"])
        self.assertAlmostEqual(large["ellP_cubed"], .8*small["ellP_cubed"])
        self.assertAlmostEqual(large["bare_radius"], 2*small["bare_radius"])
        self.assertEqual(small["a_over_c"], large["a_over_c"])

    def test_inverse_ratio_and_physical_endpoints(self):
        for coupling in (-7/36, -.05, 0., .01, .05, .09):
            model = matched_model(coupling, 1, 100)
            self.assertAlmostEqual(coupling_from_ratio(model["a_over_c"]), coupling)
        self.assertAlmostEqual(coupling_from_ratio(.5), .09)
        self.assertAlmostEqual(coupling_from_ratio(1.5), -7/36)

    def test_flux_bounds_and_incomplete_kinetic_screen(self):
        for coupling in (-7/36, .09):
            model = matched_model(coupling, 1, 100)
            self.assertGreaterEqual(min(flux_factors(model["t2"])), -1e-14)
        for coupling in (-.25, .12):
            model = matched_model(coupling, 1, 100)
            self.assertGreater(model["kinetic_prefactor"], 0)
            self.assertLess(min(flux_factors(model["t2"])), 0)

    def test_wrong_branch_is_not_a_healthy_match(self):
        root = (1+math.sqrt(.8))/.1
        self.assertAlmostEqual(1-root+.05*root**2, 0)
        self.assertLess(1-.1*root, 0)

    def test_constant_curvature_contractions(self):
        metric, einstein, h, euler = maximally_symmetric_tensors(5, -1)
        np.testing.assert_allclose(einstein, 6*metric, atol=1e-13)
        np.testing.assert_allclose(h, -12*metric, atol=1e-13)
        self.assertAlmostEqual(euler, 120)

    def test_topological_and_identically_zero_dimension_controls(self):
        for dimension, expected_density in ((3, 0), (4, 24)):
            _, _, h, euler = maximally_symmetric_tensors(dimension, -1)
            np.testing.assert_allclose(h, np.zeros_like(h), atol=1e-13)
            self.assertAlmostEqual(euler, expected_density)
        for invalid in (True, 4.0, 2, 9):
            with self.assertRaises(ValueError):
                maximally_symmetric_tensors(invalid, -1)

    def test_five_dimensional_vacuum_field_equations(self):
        model = matched_model(.05, 1.7, 600)
        metric, einstein, h, _ = maximally_symmetric_tensors(5, -1/1.7**2)
        value = einstein - 6/model["bare_radius"]**2*metric + .05*model["bare_radius"]**2*h/2
        np.testing.assert_allclose(value, np.zeros_like(value), atol=1e-12)

    def test_subtracted_integral_and_sphere_entropy_density(self):
        for cutoff in (.1, .01, .00125):
            numeric, error, evaluations = sphere_integral_subtracted(cutoff, self.numerics)
            self.assertAlmostEqual(numeric, sphere_integral_subtracted_exact(cutoff), places=11)
            self.assertGreaterEqual(error, 0)
            self.assertGreater(evaluations, 0)
        for coupling in (-.1, 0, .05):
            model = matched_model(coupling, 1.4, 700)
            self.assertAlmostEqual(sphere_prefactor(model)/(8*model["a"]), 1)

    def test_invalid_cutoff(self):
        for cutoff in (0, -1, 1, 2, True, float("nan")):
            with self.assertRaises(ValueError):
                sphere_integral_subtracted_exact(cutoff)
            with self.assertRaises(ValueError):
                sphere_integral_subtracted(cutoff, self.numerics)

    def test_c_only_degeneracy_and_two_observable_jacobian(self):
        n, x = 100., .05
        jacobian = np.array([[1-2*x, -2*n], [1-6*x, -6*n]])
        null_direction = [2*n/(1-2*x), 1]
        self.assertAlmostEqual(float(jacobian[0] @ null_direction), 0)
        self.assertNotAlmostEqual(float(jacobian[1] @ null_direction), 0)
        self.assertAlmostEqual(np.linalg.det(jacobian), -4*n)
        self.assertEqual(charge_pair(n, x), (90, 70))

    def test_dependency_and_dimension_guards(self):
        verify_dependencies(self.config)
        changed = copy.deepcopy(self.config)
        changed["model"]["bulk_dimension"] = 3
        with self.assertRaises(ValueError):
            verify_dependencies(changed)
        changed = copy.deepcopy(self.config)
        changed["dependencies"]["scripts/geometry_bridge_benchmark.py"] = "wrong"
        with self.assertRaises(ValueError):
            verify_dependencies(changed)

    def test_full_frozen_batch(self):
        models, entropy_rows, dimensions, gates, controls, elapsed = run_checks(self.config)
        self.assertEqual((len(models), len(entropy_rows), len(dimensions)), (28, 84, 8))
        self.assertTrue(all(gates.values()), gates)
        self.assertEqual(len(controls), 2)
        self.assertLess(elapsed, 60)


if __name__ == "__main__":
    unittest.main()
