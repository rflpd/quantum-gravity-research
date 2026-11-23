import copy
from fractions import Fraction
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import heavy_curvature_reach as reach
import audit_heavy_curvature_sources as sources


class HeavyCurvatureTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(60)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)
        self.config = json.loads(sources.CONFIG.read_text())
        self.matching = json.loads(reach.MATCHING.read_text())

    def test_frozen_inputs_and_source_pins(self):
        self.assertEqual(len(sources.load_config()['sources']), 3)
        self.assertEqual(len(reach.load_matching()['species']), 3)
        with patch.object(sources, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                sources.load_config()
        with patch.object(reach, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'matching'):
                reach.load_matching()

    def test_disk_reserve(self):
        with patch.object(sources.shutil, 'disk_usage') as disk:
            disk.return_value.free = 1
            with self.assertRaisesRegex(ValueError, 'reserve'):
                sources.load_config()

    def test_schwarzschild_tensor_and_invariants(self):
        tensor = reach.weyl_tensor([-2, 1, 0, 0, 0, 0, 0, 0, 0, 0])
        reach.check_weyl(tensor)
        self.assertEqual(reach.invariant_pair(tensor), (96, 48))
        K = np.einsum('a,b,c,d,abcd,abcd->', *(reach.SIGNS,)*4, tensor, tensor)
        self.assertEqual(int(K), 48)

    def test_complete_cubic_polarization_identity(self):
        result = reach.prove_cubic_identity()
        self.assertEqual(result['evaluations'], 220)
        self.assertGreater(result['nonzero_I9_evaluations'], 0)
        with patch.object(reach, 'invariant_pair', return_value=(1, 1)):
            with self.assertRaisesRegex(ValueError, 'identity'):
                reach.prove_cubic_identity()

    def test_bad_tensor_rejected(self):
        for value in ([0]*9, [0.5]*10, [101]*10):
            with self.assertRaises(ValueError):
                reach.weyl_tensor(value)
        tensor = reach.weyl_tensor([0]*10)
        tensor[0, 0, 0, 0] = 1
        with self.assertRaises(ValueError):
            reach.check_weyl(tensor)

    def test_exact_published_matching_and_multiplicity(self):
        values = {name: reach.match_coefficient(row) for name, row in self.matching['species'].items()}
        self.assertEqual(values['real_scalar'], Fraction(1, 483840))
        self.assertEqual(values['complex_scalar'], 2*values['real_scalar'])
        self.assertEqual(values['dirac'], -4*values['real_scalar'])
        wrong = dict(self.matching['species']['dirac'], copies_of_source_field=2)
        with self.assertRaisesRegex(ValueError, 'matching'):
            reach.match_coefficient(wrong)

    def test_joint_corner_respects_mass_constraint(self):
        result = reach.coupling_envelope(Fraction(1, 483840), self.config['calculation'])
        self.assertEqual(result['u_at_screen_envelope'], 10)
        self.assertEqual(result['v_at_screen_envelope'], mp.mpf('.01'))
        self.assertEqual(result['kappa_m_at_screen_envelope'], mp.mpf('.1'))
        expected = 2/(mp.mpf(483840)*mp.pi**2)*mp.mpf('.01')**2/100
        self.assertTrue(mp.almosteq(result['absolute_alpha_envelope'], expected))

    def test_envelope_monotonic_scaling(self):
        coeff = Fraction(1, 483840)
        original = reach.coupling_envelope(coeff, self.config['calculation'])
        config = dict(self.config['calculation'], u_mM_min='20')
        changed = reach.coupling_envelope(coeff, config)
        self.assertTrue(mp.almosteq(changed['absolute_alpha_envelope'], original['absolute_alpha_envelope']/16))
        config = dict(self.config['calculation'], v_kappa_over_M_max='.001')
        changed = reach.coupling_envelope(coeff, config)
        self.assertEqual(changed['v_at_screen_envelope'], mp.mpf('.001'))

    def test_invalid_arithmetic_and_mode(self):
        for number in ('nan', 'inf', '-inf', '0', '-1'):
            with self.assertRaises(ValueError):
                reach.finite(number, positive=True)
        with self.assertRaises(ValueError):
            reach.mode_response(mp.mpc(1, 1), mp.mpc(0, 1), '.001', '.001')

    def test_lifetime_derivative_and_sign(self):
        omega, shift = mp.mpc(2, -1), mp.mpc(3, 4)
        alpha = mp.mpf('1e-5')
        result = reach.mode_response(omega, shift, alpha, '0.001')
        self.assertEqual(result['rho_leading_heavy_field'], 8*alpha)
        derivative = mp.diff(lambda a: -1/mp.im(omega+a*shift), 0)
        self.assertTrue(mp.almosteq(2*alpha*derivative, result['rho_leading_heavy_field']))
        negative = reach.mode_response(omega, shift, -alpha, '0.001')
        self.assertEqual(negative['positive_rho_screen_envelope'], 0)
        self.assertIsNone(result['full_EFT_shift'])

    def test_zero_spin_source_hashes_and_no_error_reinterpretation(self):
        rows = reach.saved_responses()
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(r['source_row'][0] == 0 for r in rows))
        self.assertTrue(all(r['source_row'][3:] == [0, 0] for r in rows))
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            relative = Path(rows[0]['path']).relative_to(reach.TABLES.relative_to(reach.ROOT))
            target = root/relative
            target.parent.mkdir(parents=True)
            target.write_bytes((reach.TABLES/relative).read_bytes()+b'\n')
            with patch.object(reach, 'TABLES', root):
                with self.assertRaisesRegex(ValueError, 'hash mismatch'):
                    reach.saved_responses()

    def test_case_coverage_temperature_and_unknowns(self):
        result = reach.calculate(self.config, self.matching)
        self.assertEqual(len(result['results']), 6)
        self.assertEqual({(r['species'], r['parity']) for r in result['results']},
                         {(s, p) for s in self.config['calculation']['species'] for p in ('minus', 'plus')})
        for row in result['results']:
            self.assertTrue(mp.almosteq(row['temperature_relative_shift'], row['coupling']['signed_alpha_at_screen_envelope']/8))
            self.assertIsNone(row['full_EFT_shift'])
            self.assertIsNone(row['charged_background_shift'])
        json.dumps(reach.serial(result), allow_nan=False)


if __name__ == '__main__':
    unittest.main()
