import copy
import json
import math
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from geometry_bridge_first_law import (
    CONFIG, bulk_variation_exact, bulk_variation_numeric, coefficients, connection,
    curvature_residual_exact, curvature_residual_numeric, defect_design,
    density_matrix, entropy, log_density, metric_and_derivative, modular_variation,
    profile, quantum_first_law, run_checks, verify_dependencies,
)


class FirstLawControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(CONFIG.read_text())
        cls.numerics = cls.config["numerics"]

    def test_maximally_mixed_entropy_and_matrix_log(self):
        rho = np.eye(3) / 3
        self.assertAlmostEqual(entropy(rho), math.log(3))
        np.testing.assert_allclose(log_density(rho), -math.log(3) * np.eye(3), atol=1e-14)

    def test_noncommuting_first_law(self):
        rho = np.diag([.5, .3, .2])
        item = self.config["quantum"]["directions"][0]
        delta = np.array(item["real"]) + 1j * np.array(item["imag"])
        self.assertGreater(np.linalg.norm(rho @ delta - delta @ rho), 0.01)
        expected = -.06*math.log(.5) + .02*math.log(.3) + .04*math.log(.2)
        self.assertAlmostEqual(quantum_first_law(rho, delta), expected)
        step = 1e-4
        derivative = (entropy(rho+step*delta) - entropy(rho-step*delta)) / (2*step)
        self.assertAlmostEqual(derivative, expected, places=9)

    def test_relative_entropy_finite_change_is_not_first_law(self):
        rho = np.diag([.5, .3, .2])
        delta = np.array([[0, .03j, 0], [-.03j, 0, .04], [0, .04, 0]])
        self.assertEqual(quantum_first_law(rho, delta), 0)
        shifted = rho + .1*delta
        gap = entropy(rho) - entropy(shifted)
        direct = np.trace(shifted @ (log_density(shifted)-log_density(rho))).real
        self.assertGreater(gap, 0)
        self.assertAlmostEqual(gap, direct, places=14)

    def test_density_and_variation_rejection(self):
        invalid = (np.eye(2), np.array([[1, 1], [0, 0]]), np.diag([1., 0.]),
                   np.diag([1.1, -.1]), np.array([[float("nan")]]), np.ones(2))
        for value in invalid:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    density_matrix(value)
        for delta in (np.eye(2), np.ones((3, 3)), np.array([[0, 1], [0, 0]])):
            with self.assertRaises(ValueError):
                quantum_first_law(np.eye(2)/2, delta)

    def test_profile_derivatives(self):
        coeff = [-.1, .04, -.07]
        self.assertAlmostEqual(profile(1., coeff), -.13)
        self.assertAlmostEqual(profile(1., coeff, 1), -.46)
        self.assertAlmostEqual(profile(1., coeff, 2), -1.82)
        with self.assertRaises(ValueError):
            profile(1., coeff, 3)

    def test_analytic_bulk_coefficients(self):
        for radius in (.5, 1., 1.5):
            coeff = [-.1, .04, -.07]
            expected = 60*.1*radius**2/18 - 60*.04*radius**4/45 + 4*60*.07*radius**6/315
            self.assertAlmostEqual(bulk_variation_exact(radius, 60, coeff), expected)

    def test_bulk_quadrature_and_modular_normalization(self):
        for radius in (.5, 1., 1.5):
            for coeff in ([-.1, 0, 0], [-.1, .04, -.07]):
                value, error, neval = bulk_variation_numeric(radius, 2, 60, coeff, self.numerics)
                self.assertAlmostEqual(value, bulk_variation_exact(radius, 60, coeff), places=12)
                self.assertGreaterEqual(error, 0)
                self.assertGreater(neval, 0)
                self.assertAlmostEqual(modular_variation(radius, 60, coeff, self.numerics), 60*.1*radius**2/18)

    def test_dictionary_and_coordinate_scaling(self):
        coeff = np.array([-.1, .04, -.07])
        value = bulk_variation_numeric(1., .75, 60, coeff, self.numerics)[0]
        self.assertAlmostEqual(bulk_variation_numeric(1., 2., 600, coeff, self.numerics)[0], 10*value)
        scaled = coeff / np.array([2.**2, 2.**4, 2.**6])
        self.assertAlmostEqual(bulk_variation_exact(2., 60, scaled), value)

    def test_empty_ads_connection(self):
        gamma = connection(.7, 2., [0, 0, 0], 0.)
        self.assertAlmostEqual(gamma[0, 0, 2], -1/.7)
        self.assertAlmostEqual(gamma[2, 0, 0], -1/.7)
        self.assertAlmostEqual(gamma[2, 1, 1], 1/.7)
        np.testing.assert_allclose(gamma, gamma.swapaxes(1, 2), atol=1e-14)

    def test_vacuum_mass_family_curvature_zero(self):
        for eta in (-.02, .02):
            result = curvature_residual_numeric(.8, 1.7, [-.1, 0, 0], eta, 1e-20)
            np.testing.assert_allclose(result, np.zeros((3, 3)), atol=1e-12)

    def test_off_shell_curvature_independent_construction(self):
        coeff = [-.1, .04, -.07]
        eta, z = .02, .9
        numeric = curvature_residual_numeric(z, 2., coeff, eta, 1e-20)
        exact = curvature_residual_exact(z, 2., coeff, eta)
        np.testing.assert_allclose(numeric, exact, atol=1e-12)
        self.assertAlmostEqual(numeric[1, 1], eta * (2*.04*z**2 - 4*.07*z**4))
        self.assertGreater(np.max(np.abs(numeric)), 1e-4)

    def test_one_interval_cancellation_is_not_enough(self):
        coeff = [-.1, .04, -.07]
        self.assertAlmostEqual(bulk_variation_exact(1., 60, coeff), modular_variation(1., 60, coeff, self.numerics))
        self.assertAlmostEqual(float(defect_design([.5], 60)[0] @ coeff), -.0025)
        self.assertAlmostEqual(float(defect_design([1.5], 60)[0] @ coeff), .3375)

    def test_rank_and_null_direction(self):
        single = defect_design([1.], 60)
        several = defect_design([.5, 1., 1.5], 60)
        self.assertEqual(np.linalg.matrix_rank(single), 1)
        self.assertEqual(np.linalg.matrix_rank(several), 2)
        np.testing.assert_array_equal(several @ [1, 0, 0], [0, 0, 0])

    def test_invalid_geometry_and_dependency_changes(self):
        for coeff in ([1, 2], [1, 2, float("nan")]):
            with self.assertRaises(ValueError):
                coefficients(coeff)
        for radius in (0, -1, float("inf"), True):
            with self.assertRaises(ValueError):
                bulk_variation_exact(radius, 60, [-.1, 0, 0])
        with self.assertRaises(ValueError):
            metric_and_derivative(2., 1., [-1, 0, 0], 1.)
        with self.assertRaises(ValueError):
            defect_design([], 60)
        changed = copy.deepcopy(self.config)
        changed["dependencies"]["scripts/geometry_bridge_benchmark.py"] = "wrong"
        with self.assertRaises(ValueError):
            verify_dependencies(changed)

    def test_full_declared_batch(self):
        quantum, intervals, curvature, gates, ranks, elapsed = run_checks(self.config)
        self.assertEqual((len(quantum), len(intervals), len(curvature)), (8, 36, 48))
        self.assertTrue(all(gates.values()), gates)
        self.assertLess(elapsed, 60)
        self.assertEqual(ranks["three_intervals"]["rank"], 2)


if __name__ == "__main__":
    unittest.main()
