import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from discovery_causal_filter import (
    apply_filter, cell_grid, cell_weights, direct_piecewise_pv, finite_hilbert_matrix,
    full_line_hilbert, load_configuration, make_cases, metric_rows, noise_vector,
    periodic_hilbert, periodic_projection, previous_seconds, rational_response,
    verify_result_bundle,
)


class DiscoveryCausalFilterTests(unittest.TestCase):
    def test_frozen_configuration(self):
        execution, proposal = load_configuration()
        self.assertEqual(execution["version"], 1)
        self.assertEqual(proposal["resources"]["new_acquisition_bytes_max"], 0)

    def test_cell_centres_and_invalid_inputs(self):
        x = cell_grid(4., 17)
        self.assertTrue(np.array_equal(x, -x[::-1]))
        self.assertEqual(x[8], 0.)
        self.assertLess(x[-1], 4.)
        for width, count in ((0, 17), (-1, 17), (float("nan"), 17), (4, 16), (4, 1), (4, True)):
            with self.assertRaises(ValueError):
                cell_grid(width, count)

    def test_matrix_constant_and_parity(self):
        for n in (3, 17, 65):
            x, matrix = cell_grid(4., n), finite_hilbert_matrix(4., n)
            np.testing.assert_allclose(matrix @ np.ones(n), np.log((4-x)/(4+x))/np.pi, atol=2e-13)
            np.testing.assert_allclose(matrix[::-1, ::-1], -matrix, atol=2e-13)

    def test_piecewise_matches_independent_quadrature(self):
        x, matrix = cell_grid(4., 17), finite_hilbert_matrix(4., 17)
        for values in (x, np.cos(x) + .3 * np.sin(2*x)):
            for index in (0, 4, 8, 12, 16):
                expected, _ = direct_piecewise_pv(x, values, 4., index, 1e-10, 1e-8, 200)
                self.assertAlmostEqual(matrix[index] @ values, expected, places=9)

    def test_full_line_sign_and_rational_pair(self):
        for x in (-1., 0., 1.):
            expected = rational_response(x)
            real, _, _ = full_line_hilbert(lambda u: float(rational_response(u).real), x, 32., 1e-9, 1e-7, 400)
            imag, _, _ = full_line_hilbert(lambda u: float(rational_response(u).imag), x, 32., 1e-9, 1e-7, 400)
            self.assertAlmostEqual(real, -expected.imag, places=8)
            self.assertAlmostEqual(imag, expected.real, places=8)

    def test_periodic_sign_and_idempotence(self):
        theta = 2*np.pi*np.arange(65)/65
        np.testing.assert_allclose(periodic_hilbert(np.cos(3*theta)), -np.sin(3*theta), atol=1e-13)
        causal = np.exp(3j*theta)
        np.testing.assert_allclose(periodic_projection(causal), causal, atol=1e-13)
        np.testing.assert_allclose(periodic_projection(causal.conj()), 0., atol=1e-13)
        values = np.cos(theta) + .2j*np.sin(2*theta)
        np.testing.assert_allclose(periodic_projection(periodic_projection(values)), periodic_projection(values), atol=1e-13)
        self.assertAlmostEqual(abs(periodic_hilbert(np.ones(65))).max(), 0., places=13)

    def test_simultaneous_update_and_oracle_affine_offset(self):
        x, matrix = cell_grid(4., 17), finite_hilbert_matrix(4., 17)
        values = rational_response(x)
        expected = (values.real+matrix@values.imag)/2 + 1j*(values.imag-matrix@values.real)/2
        np.testing.assert_allclose(apply_filter(matrix, values), expected, atol=1e-14)
        tail = .1 + .2j*x
        np.testing.assert_allclose(apply_filter(matrix, values, tail)-expected, -.5j*tail, atol=1e-14)
        stacked = np.column_stack((values, values.conj()))
        np.testing.assert_allclose(apply_filter(matrix, stacked)[:, 0], expected, atol=1e-14)

    def test_no_silent_endpoint_or_centre_exclusions(self):
        x = cell_grid(4., 17)
        weights = cell_weights(x, 4.)
        self.assertTrue((weights > 0).all())
        self.assertAlmostEqual(weights.sum(), 8.)
        self.assertAlmostEqual(cell_weights(x, 4., (-2., 2.)).sum(), 4.)
        with self.assertRaises(ValueError):
            cell_weights(x, 4., (-5., 2.))

    def test_seed_reproducibility_and_hermitian_parity(self):
        a = noise_vector(17, 1701, .05)
        np.testing.assert_array_equal(a, noise_vector(17, 1701, .05))
        np.testing.assert_array_equal(a[::-1], a.conj())
        self.assertFalse(np.array_equal(a, noise_vector(17, 1702, .05)))
        self.assertEqual(a[8].imag, 0.)

    def test_case_count_metrics_and_oracle_labels(self):
        _, proposal = load_configuration()
        x = cell_grid(4., 17)
        truth, labels, initial = make_cases(x, proposal)
        self.assertEqual(len(labels), 11)
        snapshots = {0: np.concatenate((initial, initial), axis=1)}
        rows = metric_rows(x, 4., truth, labels, initial, snapshots, proposal)
        self.assertEqual(len(rows), 22)
        self.assertEqual({r["tail"] for r in rows}, {"zero", "oracle_truth_tail"})
        for row in rows:
            self.assertAlmostEqual(row["parity_max_error"], 0.)
            if row["noise"] == "zero":
                self.assertEqual(row["full_relative_error"], 0.)
                self.assertIsNone(row["contaminant_gain"])
            else:
                self.assertAlmostEqual(row["contaminant_gain"], 1.)

    def test_failure_and_unfinalized_run_budget_accounting(self):
        with tempfile.TemporaryDirectory() as directory:
            for name, item in (("run_1", {"status": "FAILED_PRESERVED", "experiment_wall_seconds": 2.}),
                               ("run_2", {"status": "RUNNING", "allocated_seconds": 10.})):
                path = Path(directory) / name
                path.mkdir()
                (path / "summary.json").write_text(json.dumps(item))
            self.assertEqual(previous_seconds(directory), 12.)

    def test_unphysical_response_and_bad_filter_input(self):
        for omega, gamma in ((0, .2), (1, 0), (1, -.2), (float("inf"), .2)):
            with self.assertRaises(ValueError):
                rational_response(0., omega, gamma)
        with self.assertRaises(ValueError):
            apply_filter(np.eye(3), np.ones(4))
        with self.assertRaises(ValueError):
            apply_filter(np.eye(3), np.array([1., 2., float("nan")]))
        with self.assertRaises(ValueError):
            periodic_hilbert(np.ones(4))

    def test_result_verifier_rejects_tampering(self):
        _, proposal = load_configuration()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "sample.csv").write_text("changed")
            (root / "MANIFEST.json").write_text(json.dumps({"sample.csv": {"bytes": 7, "sha256": "0"*64}}))
            with self.assertRaises(ValueError):
                verify_result_bundle(root, proposal)

    def test_result_verifier_rejects_nonlocal_paths(self):
        _, proposal = load_configuration()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "MANIFEST.json").write_text(json.dumps({"../sample.csv": {"bytes": 0, "sha256": "0"*64}}))
            with self.assertRaises(ValueError):
                verify_result_bundle(root, proposal)


if __name__ == "__main__":
    unittest.main()
