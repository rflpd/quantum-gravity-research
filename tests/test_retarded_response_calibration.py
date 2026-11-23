from fractions import Fraction
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import audit_retarded_sources as sources
import retarded_response_calibration as response


class RetardedResponseTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(60)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)

    def test_frozen_inputs_and_disk(self):
        self.assertEqual(len(sources.load_config()['sources']), 3)
        with patch.object(sources, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                sources.load_config()
        with patch.object(sources.shutil, 'disk_usage') as disk:
            disk.return_value.free = 1
            with self.assertRaisesRegex(ValueError, 'reserve'):
                sources.load_config()

    def test_density_threshold_positivity_and_mass_scaling(self):
        for s in (-1, 0, 1, 4):
            self.assertEqual(response.tensor_density(s), 0)
        self.assertGreater(response.tensor_density(5), 0)
        self.assertTrue(mp.almosteq(response.tensor_density(20, 2), 16*response.tensor_density(5)))
        for mass in (0, -1, 'nan', 'inf', True):
            with self.assertRaises(ValueError):
                response.tensor_density(10, mass)

    def test_closed_matches_spacelike_integral(self):
        for q in ('0.000001', '1', '100'):
            self.assertLess(abs(response.fhat_closed(q)-response.fhat_quadrature(q)), mp.mpf('1e-40'))
        self.assertEqual(response.fhat_closed(0), 0)
        self.assertEqual(response.fhat_quadrature(0), 0)

    def test_threshold_and_cut_sign(self):
        self.assertEqual(response.fhat_closed(-4), -mp.mpf(2)/5)
        self.assertEqual(mp.im(response.fhat_closed('-3.9')), 0)
        plus, minus = response.fhat_closed(-5, 1), response.fhat_closed(-5, -1)
        self.assertLess(plus.imag, 0)
        self.assertEqual(minus, mp.conj(plus))
        expected = -mp.pi*(1-mp.mpf(4)/5)**mp.mpf('2.5')
        self.assertLess(abs(plus.imag-expected), mp.mpf('1e-50'))
        self.assertLess(abs(-25*plus.imag/(960*mp.pi**2)-mp.pi*response.tensor_density(5)), mp.mpf('1e-50'))

    def test_principal_value_independent_quadrature(self):
        for x in ('4.1', '10', '100'):
            value, error, count = response.principal_value(x)
            self.assertLess(abs(value-response.fhat_closed(-mp.mpf(x)).real), mp.mpf('1e-10'))
            self.assertLess(error, 1e-10)
            self.assertGreater(count, 0)
        with self.assertRaises(ValueError):
            response.principal_value(4)

    def test_upper_half_plane_reality_condition(self):
        omega = mp.mpc('3', '.25')
        q, closed, integral = response.retarded_upper(omega, '.5')
        self.assertLess(q.imag, 0)
        self.assertLess(abs(closed-integral), mp.mpf('1e-40'))
        _, reflected, _ = response.retarded_upper(-mp.conj(omega), '.5')
        self.assertLess(abs(reflected-mp.conj(closed)), mp.mpf('1e-40'))
        for bad in (3, 3-1j):
            with self.assertRaisesRegex(ValueError, 'QNM sheet'):
                response.retarded_upper(bad, 0)

    def test_series_exact_first_coefficients(self):
        self.assertEqual(response.series_coefficients(3), [Fraction(1, 14), Fraction(-1, 252), Fraction(1, 2772)])
        for q in ('-3', '-1', '.1', '3'):
            for terms in (1, 3, 8):
                approx, bound = response.low_energy_series(q, terms)
                self.assertLessEqual(abs(approx-response.fhat_quadrature(q)), bound)

    def test_series_rejects_extrapolation_and_invalid_counts(self):
        for q in (-4, 4, 5, 'nan', 'inf', True):
            with self.assertRaises(ValueError):
                response.low_energy_series(q, 3)
        for count in (0, -1, 1.5, True, 64):
            with self.assertRaises(ValueError):
                response.low_energy_series(1, count)

    def test_real_cut_requires_prescription(self):
        for q in (-4, -5):
            with self.assertRaisesRegex(ValueError, 'principal value'):
                response.fhat_quadrature(q)
        for q in ('nan', 'inf', True):
            with self.assertRaises(ValueError):
                response.fhat_closed(q)
        with self.assertRaises(ValueError):
            response.fhat_closed(-5, 0)

    def test_projector_ward_checks(self):
        for k in ([2, 1, .5, .25], [0, 1, 2, 0]):
            row = response.projector_checks(k)
            for name, value in row.items():
                if name not in ('vector', 'k2'):
                    self.assertLess(abs(value), 1e-12, name)
        for k in ([1, 1, 0, 0], [1, 2], [1, 2, float('nan'), 0]):
            with self.assertRaises(ValueError):
                response.projector_checks(k)

    def test_dimensional_audit_keeps_assumptions(self):
        audit = response.scaling_audit()
        self.assertIn('fixed', audit['assumptions'])
        for row in audit['rows']:
            self.assertEqual(Fraction(row['mass_power_at_fixed_dimensionful_couplings'])-Fraction(row['claimed_mass_power']), 2)
            self.assertEqual(Fraction(row['printed_deltaL_length_power'])-Fraction(row['L0_length_power']), 2)

    def test_full_frozen_calibration(self):
        config = json.loads(sources.CONFIG.read_text())
        result = response.calculate(config)
        self.assertTrue(result['all_checks_pass'])
        self.assertIsNone(result['physical_gravitational_QNM_shift'])
        self.assertIsNone(result['heavy_cubic_matching'])
        self.assertEqual(sum(len(result[name]) for name in ('spacelike', 'timelike', 'upper_half_plane', 'low_energy', 'projectors')), 39)
        json.dumps(response.serial(result), allow_nan=False)


if __name__ == '__main__':
    unittest.main()
