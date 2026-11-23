import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from discovery_mediation_calibration import (
    BASIS, INITIAL, SUCCESS, cases, critical_symmetric_transfer, evaluate_case,
    evolve, fidelity_bound, fock_generator, induced_state, interval_bound,
    load_configuration, previous_seconds, rotation_generators, two_body_control,
    verify_bundle,
)


class MediationCalibrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = load_configuration()

    def test_frozen_contract_and_case_coverage(self):
        self.assertEqual(self.config["resources"]["new_acquisition_bytes_max"], 0)
        planned = cases(self.config)
        self.assertEqual(len(planned), 269)
        self.assertEqual(len({m["id"] for m, _ in planned}), 269)
        self.assertTrue(all(h.shape == (2, 4, 4) for _, h in planned))

    def test_fock_basis_and_number_operator(self):
        self.assertEqual(len(BASIS), 10)
        self.assertEqual(len(SUCCESS), 4)
        np.testing.assert_allclose(fock_generator(np.eye(4)), 2*np.eye(10), atol=1e-14)
        np.testing.assert_array_equal(induced_state(np.eye(4)), INITIAL)

    def test_invalid_generators_and_propagators(self):
        for h in (np.eye(3), np.full((4, 4), float("nan")), np.triu(np.ones((4, 4)))):
            with self.assertRaises(ValueError):
                fock_generator(h)
        with self.assertRaises(ValueError):
            induced_state(2*np.eye(4))

    def test_bound_domains_and_endpoints(self):
        self.assertEqual(fidelity_bound(0, 0), .5)
        self.assertEqual(fidelity_bound(.5, .5), 1.)
        self.assertEqual(fidelity_bound(1, 1), .5)
        for args in ((0, 1), (1, 0), (-.1, .1), (1.1, .1), (math.nan, 0), (True, 0)):
            with self.assertRaises(ValueError):
                fidelity_bound(*args)

    def test_interval_bound_and_threshold_inverse(self):
        self.assertEqual(interval_bound(.8, .1), 1.)
        for cap in (.001, .01, .1, .5):
            for fraction in (0., .3, 1.):
                self.assertLessEqual(fidelity_bound(cap*fraction, cap), interval_bound(cap, cap))
        for excess in self.config["cases"]["target_fidelity_excesses"]:
            cap = critical_symmetric_transfer(excess)
            self.assertAlmostEqual(fidelity_bound(cap, cap), .5+excess, places=14)
        for value in (0, .5, -1, math.nan):
            with self.assertRaises(ValueError):
                critical_symmetric_transfer(value)

    def test_rotation_saturation_and_independent_fock_evolution(self):
        for left, right in ((.01, .01), (.1, .25), (.5, .5), (.9, .1)):
            metadata = {"id": "test", "kind": "saturating_rotation",
                        "declared_left": left, "declared_right": right, "phase_pi": 0.}
            row, u, fock, induced = evaluate_case(metadata, rotation_generators(left, right), self.config)
            self.assertTrue(row["pass"])
            self.assertAlmostEqual(row["fidelity"], fidelity_bound(left, right), places=13)
            np.testing.assert_allclose(fock, induced, atol=1e-13)

    def test_identical_populations_different_fixed_witness(self):
        up, plus = evolve(rotation_generators(.5, .5, 0.))
        um, minus = evolve(rotation_generators(.5, .5, np.pi))
        np.testing.assert_allclose(abs(up)**2, abs(um)**2, atol=1e-14)
        first, second = plus[SUCCESS], minus[SUCCESS]
        self.assertAlmostEqual(np.vdot(first, first).real, .5, places=13)
        self.assertAlmostEqual(np.vdot(second, second).real, .5, places=13)
        self.assertAlmostEqual(abs(first[0]+first[3])**2, 1., places=13)
        self.assertLess(abs(second[0]+second[3])**2, 1e-25)

    def test_hong_ou_mandel_rejection_not_fidelity_zero(self):
        h = np.zeros((4, 4), dtype=complex)
        h[0, 2] = h[2, 0] = np.pi/4
        row, _, state, _ = evaluate_case({"id": "hom", "kind": "same_path_interference"}, [h], self.config)
        self.assertTrue(row["pass"])
        self.assertIsNone(row["fidelity"])
        self.assertLess(row["success_probability"], 1e-24)
        self.assertAlmostEqual(np.linalg.norm(state), 1., places=13)

    def test_local_generators_cannot_entangle_input(self):
        h = np.array([[.1, .2j, 0, 0], [-.2j, .3, 0, 0],
                      [0, 0, .4, .1], [0, 0, .1, -.3]])
        row, _, _, _ = evaluate_case({"id": "local", "kind": "local"}, [h], self.config)
        self.assertTrue(row["pass"])
        self.assertLess(row["concurrence"], 1e-13)

    def test_rare_success_is_not_discarded(self):
        delta = 1e-9
        row, _, _, _ = evaluate_case({"id": "rare", "kind": "rare_success",
            "declared_left": delta, "declared_right": 1-delta, "phase_pi": 0.},
            rotation_generators(delta, 1-delta), self.config)
        self.assertTrue(row["pass"])
        self.assertAlmostEqual(row["fidelity"], 1., places=8)
        self.assertAlmostEqual(row["success_probability"], 2*delta*(1-delta), delta=1e-15)

    def test_piecewise_time_order_matters_and_matches_fock(self):
        h1, h2 = np.zeros((4, 4), complex), np.zeros((4, 4), complex)
        h1[0, 1] = h1[1, 0] = .4
        h2[1, 2] = h2[2, 1] = .5
        u, state = evolve([h1, h2])
        reversed_u, _ = evolve([h2, h1])
        self.assertGreater(np.max(abs(u-reversed_u)), .01)
        np.testing.assert_allclose(state, induced_state(u), atol=1e-13)

    def test_two_body_interaction_is_out_of_domain(self):
        row = two_body_control()
        self.assertTrue(row["pass"])
        self.assertGreater(row["fidelity"], .99)
        self.assertEqual(row["single_particle_cross_transfer"], 0.)

    def test_budget_charges_failures_and_unfinished_runs(self):
        with tempfile.TemporaryDirectory() as folder:
            for name, item in (("run_1", {"status": "FAILED_PRESERVED", "experiment_wall_seconds": 2.}),
                               ("run_2", {"status": "RUNNING", "allocated_seconds": 5.})):
                path = Path(folder) / name
                path.mkdir()
                (path / "summary.json").write_text(json.dumps(item))
            self.assertEqual(previous_seconds(folder), 7.)

    def test_verifier_rejects_missing_tampered_and_escaping_artifacts(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for value in ({}, {"../outside": {"bytes": 0, "sha256": "0"*64}},
                          {"bad.json": {"bytes": 0, "sha256": "0"*64}}):
                (root / "bad.json").write_text("changed")
                (root / "MANIFEST.json").write_text(json.dumps(value))
                with self.assertRaises(ValueError):
                    verify_bundle(root, self.config)


if __name__ == "__main__":
    unittest.main()
