import json
import copy
import math
from pathlib import Path
import sys
import unittest

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import loggamma

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_mellin_error_budget as model
from holographic_mellin_inverse import entropy_coefficient
from holographic_static_frequency import verify


class MellinErrorBudgetTests(unittest.TestCase):
    def test_exact_centered_kernel_bound(self):
        with mp.workdps(50):
            self.assertLess(abs(model.absolute_kernel_bound(mp.mpf('.25'), mp.mpf('.25'))-60/mp.pi), mp.mpf('1e-45'))

    def test_gamma_moments_and_exponential_tail(self):
        c, lam, L = .25, 2.5, 4
        for increment in (0, 2):
            a = c+increment/2
            f = lambda x: np.exp(2*loggamma(a+1j*x).real)/np.pi
            value = quad(f, 0, np.inf, epsabs=1e-12)[0]
            expected = float(model.gamma_moment(mp.mpf(c), increment))
            self.assertAlmostEqual(value, expected, places=11)
            tail = quad(f, L, np.inf, epsabs=1e-16)[0]
            upper = float(2*mp.exp(-lam*L)*mp.gamma(2*a)/(2*mp.cos(lam/2))**(2*a))
            self.assertLess(tail, upper)

    def test_asymmetric_crossing_powers(self):
        with mp.workdps(50):
            A, a, b, D = map(mp.mpf, ('.1', '.12', '.31', '1.5'))
            def terms(x):
                z = A*(1-x*x)
                return (z**(2*a+2*b)*(1-z)**(-2*b)
                        +z**(2*D-2*b)*(1-z)**(2*a+2*b-2*D)
                        +z**(2*D-2*a)*(1-z)**(-2*b))/2
            value = mp.quad(terms, [0, 1])
            self.assertLess(value, model.spatial_bound(A, a, b))
            self.assertNotEqual(model.spatial_bound(A, a, b), model.spatial_bound(A, b, a))

    def test_refinements_reduce_relevant_bounds(self):
        initial = model.bounds(.3, count=128, step=.06, cutoff=8)
        final = model.bounds(.3)
        for key in ('pole_bound', 'mesh_bound', 'frequency_tail_bound'):
            self.assertLess(final[key], initial[key])
        changed = model.bounds(.3, cutoff=10.001)
        self.assertEqual(changed['retained_frequency_index'], 251)
        self.assertAlmostEqual(changed['actual_cutoff'], 10.04)

    def test_observed_mesh_change_inside_analytic_budget(self):
        coarse = entropy_coefficient(.2, nodes=32, count=128, step=.1, cutoff=5)
        fine = entropy_coefficient(.2, nodes=32, count=512, step=.04, cutoff=10)
        upper = model.bounds(.2, count=128, step=.1, cutoff=5)['covered_error_bound']
        self.assertLess(abs(coarse-fine), upper)

    def test_validation(self):
        for kwargs in (dict(angle=0), dict(angle=math.pi/2), dict(angle=.2, count=1),
                       dict(angle=.2, step=0), dict(angle=.2, cutoff=-1),
                       dict(angle=.2, contour=.5), dict(angle=.2, dps=10)):
            with self.assertRaises(ValueError):
                model.bounds(**kwargs)
        with self.assertRaises(ValueError):
            model.mesh_bound(mp.mpf('.1'), mp.mpf('.04'), mp.mpf('.25'), mp.mpf('.25'))

    def test_report_and_scope(self):
        result = model.build()
        model.verify_report(json.loads(model.OUT.read_text()), result)
        wrong = copy.deepcopy(result)
        wrong['rows'][0]['pole_bound'] *= 2
        with self.assertRaises(AssertionError):
            model.verify_report(wrong, result)
        for key in ('entropy_x_quadrature_bounded', 'floating_roundoff_bounded',
                    'explicit_pole_evaluation_error_bounded', 'total_numeric_error_certified',
                    'physical_higher_G_remainder_bounded', 'novelty_established'):
            self.assertFalse(result[key], key)


if __name__ == '__main__':
    unittest.main()
