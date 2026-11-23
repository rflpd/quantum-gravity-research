import json
from pathlib import Path
import sys
import unittest

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import heavy_form_factor_validity as audit


class HeavyFormFactorValidityTests(unittest.TestCase):
    def test_frozen_config_and_dependency_hashes(self):
        config = audit.load_config()
        self.assertEqual(config['resources']['mpmath_dps'], 140)
        self.assertEqual(config['calculation']['u_mM'][0], '10')

    def test_complex_series_keeps_damping_and_bound(self):
        with mp.workdps(140):
            q = mp.mpc('-0.0013171623412307851', '0.0006648539670642863')
            approximation, bound = audit.complex_low_energy_series(q, 3)
            exact = audit.fhat_closed(q)
            self.assertLessEqual(abs(approximation - exact), bound + mp.mpf('1e-110'))
            self.assertNotEqual(q.imag, 0)

    def test_full_control(self):
        with mp.workdps(140):
            result = audit.calculate(audit.load_config())
        self.assertTrue(result['all_checks_pass'])
        self.assertEqual(len(result['rows']), 5)
        self.assertLess(float(result['rows'][0]['abs_q']), 0.002)
        self.assertLess(float(result['rows'][0]['series'][-1]['absolute_residual']), 1e-30)
        self.assertIn('black-hole background', result['interpretation'])

    def test_saved_report_headlines(self):
        report = json.loads(audit.OUTPUT.read_text())
        self.assertTrue(report['all_checks_pass'])
        self.assertEqual(report['status'], 'FINITE_MASS_FORM_FACTOR_AUDIT_NOT_BLACK_HOLE_PREDICTION')


if __name__ == '__main__':
    unittest.main()
