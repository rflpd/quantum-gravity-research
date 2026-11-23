import copy
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from geometry_bridge_benchmark import (
    CONFIG, SCHEMES, check_budget, cft_universal_entropy, cutoff_correction,
    digest, exact_length, leading_length, numerical_length, path_parameters,
    replica_entropy, replica_log_moment, run_cases, source_records, validate_pdf,
)


class GeometryBridgeBenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(CONFIG.read_text())
        cls.numerics = cls.config["numerics"]

    def test_boundary_anchored_known_value(self):
        self.assertAlmostEqual(exact_length(1, .4, 1, "boundary_anchored"), 2 * math.log(2), places=14)

    def test_cutoff_endpoints_known_value(self):
        self.assertAlmostEqual(exact_length(2, 1, 1, "cutoff_endpoints"), 2 * math.log(1 + math.sqrt(2)), places=14)

    def test_endpoint_conventions_are_distinct(self):
        circle, angle, width, _ = path_parameters(1, .2, 1, "boundary_anchored")
        self.assertAlmostEqual(circle * math.sin(angle), .2)
        self.assertLess(width, 1.)
        _, _, width, _ = path_parameters(1, .2, 1, "cutoff_endpoints")
        self.assertEqual(width, 1.)

    def test_quadrature_matches_both_closed_forms(self):
        for scheme in SCHEMES:
            for ratio in (1e-4, .01, .4):
                with self.subTest(scheme=scheme, ratio=ratio):
                    value, error, evaluations = numerical_length(1, ratio, 1.7, scheme, self.numerics)
                    self.assertAlmostEqual(value, exact_length(1, ratio, 1.7, scheme), places=9)
                    self.assertGreaterEqual(error, 0)
                    self.assertGreater(evaluations, 0)

    def test_radius_and_coordinate_scaling(self):
        for scheme in SCHEMES:
            value = exact_length(1, .02, 1, scheme)
            self.assertAlmostEqual(exact_length(4, .08, 3, scheme), 3 * value)

    def test_cutoff_corrections_and_signs(self):
        for scheme, sign in zip(SCHEMES, (-1, 1)):
            for ratio in (1e-4, .1, .4):
                difference = exact_length(1, ratio, 2, scheme) - leading_length(1, ratio, 2)
                self.assertAlmostEqual(difference, cutoff_correction(1, ratio, 2, scheme), places=13)
                self.assertGreater(sign * difference, 0)

    def test_stable_correction_below_subtraction_precision(self):
        for scheme, sign in zip(SCHEMES, (-1, 1)):
            value = cutoff_correction(1, 1e-10, 1, scheme)
            self.assertAlmostEqual(value / (sign * 2e-20), 1, places=14)

    def test_replica_normalization_and_derivative(self):
        self.assertEqual(replica_log_moment(1, 1, .001, 60), 0)
        cft = cft_universal_entropy(1, .001, 60)
        self.assertAlmostEqual(replica_entropy(1, .001, 60, 1e-5) / cft, 1, places=9)

    def test_entropy_difference_cancels_fixed_cutoff(self):
        expected = 60 / 3 * math.log(2)
        for cutoff in (.001, .01):
            actual = cft_universal_entropy(2, cutoff, 60) - cft_universal_entropy(1, cutoff, 60)
            self.assertAlmostEqual(actual, expected, places=12)

    def test_invalid_parameters(self):
        for invalid in (0, -1, float("nan"), float("inf"), True):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    exact_length(invalid, .01, 1, "boundary_anchored")
                with self.assertRaises(ValueError):
                    cft_universal_entropy(1, .01, invalid)
        for cutoff in (.5, 1):
            with self.assertRaises(ValueError):
                exact_length(1, cutoff, 1, "boundary_anchored")
        with self.assertRaises(ValueError):
            exact_length(1, .01, 1, "unknown")
        for n in (0, -1, complex(1, float("nan"))):
            with self.assertRaises(ValueError):
                replica_log_moment(n, 1, .01, 60)

    def test_pdf_size_and_magic_guards(self):
        validate_pdf(b"%PDF-1.4\n", 20)
        for payload, limit in ((b"<html>error</html>", 30), (b"%PDF-1.4\n", 3)):
            with self.assertRaises(ValueError):
                validate_pdf(payload, limit)

    def test_budget_and_parent_hash_guards(self):
        with self.assertRaises(ValueError):
            check_budget(self.config, 0)
        changed = copy.deepcopy(self.config)
        changed["resources"]["new_stored_source_bytes_max"] = 20 * 1024**3
        with self.assertRaises(ValueError):
            check_budget(changed, 1000 * 1024**3)
        changed = copy.deepcopy(self.config)
        changed["protocol_sha256"] = "incorrect"
        with self.assertRaises(ValueError):
            check_budget(changed, 1000 * 1024**3)

    def test_cached_sources_fail_closed_on_tampering(self):
        config = copy.deepcopy(self.config)
        config["sources"] = config["sources"][:1]
        item = config["sources"][0]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / item["name"]
            payload = b"%PDF-1.4\ntest fixture\n"
            path.write_bytes(payload)
            receipt = {"url": item["url"], "arxiv_version": item["arxiv_version"],
                       "bytes": len(payload), "sha256": digest(payload)}
            path.with_suffix(".pdf.receipt.json").write_text(json.dumps(receipt))
            self.assertEqual(len(source_records(config, raw=directory)), 1)
            path.write_bytes(payload + b"changed")
            with self.assertRaises(ValueError):
                source_records(config, raw=directory)

    def test_full_grid_and_negative_controls(self):
        rows, controls, _ = run_cases(self.config)
        self.assertEqual(len(rows), 48)
        self.assertTrue(all(value for row in rows for key, value in row.items() if key.startswith("gate_")))
        self.assertTrue(all(value for key, value in controls.items() if key.endswith(("_pass", "_rejected"))))


if __name__ == "__main__":
    unittest.main()
