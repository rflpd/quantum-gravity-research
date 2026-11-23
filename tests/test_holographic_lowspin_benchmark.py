import copy
import json
from pathlib import Path
import sys
import unittest

import mpmath as mp
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_lowspin_benchmark as model


class LowspinBenchmarkTests(unittest.TestCase):
    def test_mode_norm_and_two_particle_factor(self):
        y, x = sp.symbols('y x', positive=True)
        D = 1+x
        norm = 2*D*sp.integrate(y**(2*D-1), (y, 0, 1))
        self.assertEqual(sp.simplify(norm), 1)
        a = sp.zeros(6)
        for n in range(1, 6):
            a[n-1, n] = sp.sqrt(n)
        operator = a.T*a.T*a*a
        self.assertEqual(operator[2, 2]-2*operator[1, 1]+operator[0, 0], 2)

    def test_fixed_boundary_metric_and_regular_center(self):
        y, x = sp.symbols('y x', positive=True)
        D = 1+x
        htt = D/sp.pi
        hrr = D/sp.pi*(1-y**(2*x))
        self.assertEqual(sp.limit(y**2*htt, y, 0, dir='+'), 0)
        self.assertEqual(sp.limit(y**2*hrr, y, 0, dir='+'), 0)
        self.assertEqual(sp.limit(hrr, y, 1), 0)
        self.assertEqual(sp.limit(htt, y, 0, dir='+'), D/sp.pi)
        self.assertEqual(sp.limit(y**2*(htt+1/y**2), y, 0, dir='+'), 1)

    def test_exact_equations_and_normalization(self):
        result = model.identities()
        self.assertEqual(set(result['zero_residuals'].values()), {'0'})
        self.assertEqual(result['D_3_2'], '-9/2')
        self.assertEqual(result['real_pair_D_3_2'], '0')
        self.assertEqual(result['real_pair_D_2'], '-8/15')

    def test_direct_source_contraction(self):
        with mp.workdps(50):
            for D in (mp.mpf('1.2'), mp.mpf('1.5'), mp.mpf('2.5')):
                gamma = model.published_gravity(2, D)
                direct = -model.source_stress_integral(D)/2
                self.assertLess(abs(gamma/direct-1), mp.mpf('1e-40'))

    def test_dimension_limit(self):
        with mp.workdps(50):
            D = mp.mpf('1.5')
            target = model.published_gravity(2, D)
            errors = [abs(model.published_gravity(2+mp.mpf(step), D)-target)
                      for step in ('0.01', '0.001', '0.0001')]
            self.assertLess(errors[1], errors[0]/5)
            self.assertLess(errors[2], errors[1]/5)

    def test_wrong_channel_is_detectable(self):
        row = model.row(2.)
        charged = float(row['source_values'][-1]['source_G'])
        self.assertAlmostEqual(charged-row['old_real_total_G'], 8/15, places=11)
        self.assertGreater(abs(charged-row['old_real_total_G']), .5)

    def test_invalid_domain(self):
        for D in (1., 0., float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                model.source_stress_integral(D)
        for d, D in ((1, 1.5), (3, 1.5), (float('nan'), 1.5)):
            with self.assertRaises(ValueError):
                model.published_gravity(d, D)

    def test_report_replay_and_wrong_factor(self):
        result = model.build()
        model.verify_report(json.loads(model.OUT.read_text()), result)
        wrong = copy.deepcopy(result)
        wrong['rows'][1]['old_number_G'] *= 2
        with self.assertRaises(AssertionError):
            model.verify_report(wrong, result)
        self.assertFalse(result['independent_full_entropy_benchmark'])
        self.assertFalse(result['independent_real_pair_benchmark'])
        self.assertFalse(result['novelty_established'])


if __name__ == '__main__':
    unittest.main()
