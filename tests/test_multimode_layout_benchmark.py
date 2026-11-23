import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import benchmark_gw250114_layouts as benchmark


class LayoutBenchmarkControls(unittest.TestCase):
    def fixtures(self):
        common = {"versions": {"numpyro": "test"}, "library_source_sha256": {"hmc": "test"},
                  "initial_parameters": {"x": [0., 0.]}}
        left_reports = [dict(common, initial_keys=[[i, 10] for i in range(4)],
                             final_keys=[[i, 20] for i in range(4)])]
        right_reports = [dict(common, initial_keys=[[i, 10]], final_keys=[[i, 20]]) for i in range(4)]
        samples = {"x": np.arange(32.).reshape(4, 4, 2)}
        stats = {"num_steps": np.ones((4, 4), dtype=int), "diverging": np.zeros((4, 4), dtype=bool)}
        return (left_reports, samples, stats), (right_reports, copy.deepcopy(samples), copy.deepcopy(stats))

    def test_matched_keys_samples_and_discrete_paths(self):
        left, right = self.fixtures()
        self.assertTrue(benchmark.control_check(left, right, 1e-9)["passed"])

    def test_reordered_keys_rejected(self):
        left, right = self.fixtures()
        right[0].reverse()
        self.assertFalse(benchmark.control_check(left, right, 1e-9)["passed"])

    def test_mismatched_samples_and_steps_rejected(self):
        left, right = self.fixtures()
        right[1]["x"][0, 0, 0] += 1e-6
        self.assertFalse(benchmark.control_check(left, right, 1e-9)["passed"])
        left, right = self.fixtures()
        right[2]["num_steps"][0, 0] += 1
        self.assertFalse(benchmark.control_check(left, right, 1e-9)["passed"])

    def test_changed_dependencies_rejected(self):
        left, right = self.fixtures()
        right[0][0]["versions"] = {"numpyro": "changed"}
        self.assertFalse(benchmark.control_check(left, right, 1e-9)["passed"])

    def test_forecast_keeps_fixed_overhead(self):
        report = {"wall_seconds": 50., "timings": {"preflight": 5., "warmup_including_compilation": 10., "sampling": 30.}}
        self.assertEqual(benchmark.forecast_worker(report, {"warmup": 256, "draws": 128},
                                                   {"warmup": 512, "draws": 1024}), 270.)

    def test_missing_physical_diagnostic_rejected(self):
        with self.assertRaisesRegex(ValueError, "diagnostic missing"):
            benchmark.diagnostic_summary({"f": np.zeros((4, 8, 2))}, {}, {})

    def test_invalid_chunk_or_cpu_allocation_rejected(self):
        config = json.loads(benchmark.CONFIG.read_text())
        config["cpus"] = [0, 0, 1, 2]
        with self.assertRaisesRegex(ValueError, "distinct CPUs"):
            benchmark.validate_config(config)
        config = json.loads(benchmark.CONFIG.read_text())
        config["pilot"]["draws"] = 129
        with self.assertRaisesRegex(ValueError, "complete chunks"):
            benchmark.validate_config(config)

    def test_aggregation_preserves_chain_order_and_detects_corruption(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for chain in range(4):
                path = root / "control_processes" / f"chain_{chain}"
                path.mkdir(parents=True)
                np.savez(path / "samples.npz", x=np.full((1, 4, 2), chain))
                np.savez(path / "sample_stats.npz", diverging=np.zeros((1, 4), dtype=bool))
                benchmark.save_json(path / "summary.json", {
                    "status": "COMPLETED", "saved_draws_per_chain": 4, "preflight": {"passed": True},
                    "versions": {}, "library_source_sha256": {}, "initial_parameters": {},
                    "artifact_sha256": {name: benchmark.digest(path / name) for name in ("samples.npz", "sample_stats.npz")}})
            _, samples, _ = benchmark.combine(root, "control_processes", {"control": {"draws": 4}})
            np.testing.assert_array_equal(samples["x"][:, 0, 0], np.arange(4))
            with patch.object(benchmark, "digest", return_value="corrupted"):
                with self.assertRaisesRegex(ValueError, "hash mismatch"):
                    benchmark.combine(root, "control_processes", {"control": {"draws": 4}})


if __name__ == "__main__":
    unittest.main()
