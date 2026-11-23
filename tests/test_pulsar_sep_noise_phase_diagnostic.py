import json
import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_noise_phase_diagnostic import phase_delta, calculate, OUT


class NoisePhaseTest(unittest.TestCase):
    def test_trig_identity(self):
        theta = np.linspace(-12, 12, 101)
        for h in [-.1, .003, .1]:
            np.testing.assert_allclose(phase_delta(theta, 2., h), 2*(np.sin(theta+h)-np.sin(theta)), atol=4e-15)

    def test_replay(self):
        result = calculate()
        self.assertEqual(result, json.loads((OUT/'checks.json').read_text()))
        self.assertFalse(result['full_residual_derivative'])
        self.assertFalse(result['qualifies_failed_timing_column'])


if __name__ == '__main__':
    unittest.main()
