import json
from pathlib import Path
import unittest

import numpy as np

from scripts.boson_phase_gate import project_phase


class PhaseGateTests(unittest.TestCase):
    def test_exact_simple_model(self):
        x = np.linspace(0, 1, 101)
        target = 3+7*x-120*np.log1p(x/0.8)
        residual, coeff = project_phase(x, target, 0.8)
        np.testing.assert_allclose(coeff, [3, 7, -120], atol=1e-10, rtol=0)
        self.assertLess(np.max(abs(residual)), 1e-10)

    def test_carrier_nuisance_invariance(self):
        x = np.linspace(0, 1, 101)
        target = -120*np.log1p(x)-x/(1+x)
        r1, _ = project_phase(x, target, 1)
        r2, _ = project_phase(x, target+5+9*x, 1)
        np.testing.assert_allclose(r1, r2, atol=1e-10, rtol=0)

    def test_retained_author_run_consistency(self):
        root = Path(__file__).resolve().parents[1]
        result = json.loads((root/'data/derived/boson-phase-gate-v1/checks.json').read_text())
        self.assertLess(result['max_frequency_residual_Hz'], 1e-10)
        self.assertLess(result['max_phase_residual_rad'], 1e-5)
        for row in result['quadrature']:
            self.assertLess(abs(row['phase_minus_integral_rad']), 1e-5)
        self.assertTrue(result['nuisance_fit']['success'])
        self.assertLess(result['nuisance_fit']['interleaved_rms_rad'], 0.001)


if __name__ == '__main__':
    unittest.main()
