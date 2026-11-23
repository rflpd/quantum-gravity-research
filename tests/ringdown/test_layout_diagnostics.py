import os
from pathlib import Path
import sys
import unittest

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
os.sched_setaffinity(0, {12, 13})

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from benchmark_gw250114_layouts import diagnostic_summary


class LayoutDiagnosticTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(42)
        self.samples = {k: rng.normal(size=(4, 1024, 2)) for k in ("f", "g", "g_unit", "g_latent", "a_scale")}
        self.extra = {"diverging": np.zeros((4, 1024), dtype=bool), "num_steps": np.ones((4, 1024)),
                      "accept_prob": np.ones((4, 1024))}
        self.gate = {"rhat_max": 1.01, "ess_bulk_min": 400, "ess_tail_min": 400, "divergences": 0}

    def test_all_ten_parameters_in_gate(self):
        table, result = diagnostic_summary(self.samples, self.extra, self.gate)
        self.assertEqual(len(table), 10)
        self.assertTrue(result["passed"])
        self.assertIn("g_latent[1]", table.index)

    def test_divergence_fails_gate(self):
        self.extra["diverging"][0, 0] = True
        _, result = diagnostic_summary(self.samples, self.extra, self.gate)
        self.assertFalse(result["passed"])

    def test_nonmixing_old_latent_cannot_be_dropped(self):
        self.samples["g_latent"][:2] += 100.
        _, result = diagnostic_summary(self.samples, self.extra, self.gate)
        self.assertFalse(result["passed"])
        self.assertGreater(result["rhat_max"], self.gate["rhat_max"])


if __name__ == "__main__":
    unittest.main()
