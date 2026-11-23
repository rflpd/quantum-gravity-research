import json
import copy
import math
from pathlib import Path
import sys
import unittest

import mpmath as mp
import numpy as np
from scipy.integrate import quad
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_entropy_series as model
from holographic_mellin_inverse import leading_pole
from holographic_static_frequency import verify


class EntropySeriesTests(unittest.TestCase):
    def test_complex_beta_integral(self):
        for p, q in ((1+2j, -.5+1j), (2.5-3j, -2+4j), (2.5+2j, -.5-2j)):
            A = .08
            f = lambda x: .5*(A*(1-x*x))**p*(1-A*(1-x*x))**q
            numeric = quad(lambda x: f(x).real, 0, 1, epsabs=1e-13)[0]
            numeric += 1j*quad(lambda x: f(x).imag, 0, 1, epsabs=1e-13)[0]
            result = complex(model.beta_series(A, p, q, 48))
            self.assertLess(abs(result-numeric), 1e-11)
            with mp.workdps(50):
                exact = model.moment(mp.mpc(p))*mp.mpf(A)**mp.mpc(p)
                exact *= mp.hyp2f1(-q, p+1, p+1.5, A)
                self.assertLess(abs(result-complex(exact)), 1e-13)

    def test_rational_recurrence_and_pole_subtraction(self):
        z = sp.symbols('z')
        coefficients = model.rational_coefficients((1+z)/(1-2*z), z, 8)
        self.assertEqual(coefficients, [1]+[3*2**(n-1) for n in range(1, 8)])
        l, b = model.pole_coefficients(5)
        self.assertEqual(l[:4], (0, 0, 0, -18))
        self.assertEqual(b[:3], (0, 0, 3))

    def test_pole_function_reconstruction(self):
        l, b = model.pole_coefficients(64)
        for z in (.01, .05, .1):
            direct = (leading_pole((1-z)**2)+(z/(1-z))**3*leading_pole(z*z)
                      +z**3*leading_pole((1-z)**2/z**2))
            series = sum(float(bn+ln*math.log(z))*z**n for n, (ln, bn) in enumerate(zip(l, b)))
            self.assertLess(abs(series-direct), 1e-13)

    def test_pole_entropy_against_separate_quadrature(self):
        for angle in (.1, .3):
            A = math.sin(angle)**2
            def integrand(x):
                z = A*(1-x*x)
                return (leading_pole((1-z)**2)+(z/(1-z))**3*leading_pole(z*z)
                        +z**3*leading_pole((1-z)**2/z**2))/2
            numeric = quad(integrand, 0, 1, epsabs=1e-13)[0]
            self.assertLess(abs(model.pole_entropy(angle)-numeric), 1e-12)

    def test_series_bounds_and_refinement(self):
        low = model.series_tail_bounds(.3, terms=12, pole_terms=12)
        high = model.series_tail_bounds(.3)
        for key in low:
            self.assertLess(high[key], low[key])
        a = model.entropy_series(.3, terms=12, pole_terms=12)
        b = model.entropy_series(.3)
        self.assertLess(abs(a['Q1']-b['Q1']), sum(low.values()))

    def test_validation(self):
        for angle in (0, -1, math.pi/6, math.nan):
            with self.assertRaises(ValueError):
                model.entropy_series(angle)
        with self.assertRaises(ValueError):
            model.entropy_series(.2, terms=1)
        with self.assertRaises(ValueError):
            model.series_tail_bounds(.3, terms=2, cutoff=100)
        z = sp.symbols('z')
        with self.assertRaises(ValueError):
            model.rational_coefficients(1/z, z, 3)

    def test_report_replay_and_scope(self):
        result = model.build()
        model.verify_report(json.loads(model.OUT.read_text()), result)
        wrong = copy.deepcopy(result)
        wrong['rows'][0]['beta_series_tail_bound'] *= 2
        with self.assertRaises(AssertionError):
            model.verify_report(wrong, result)
        self.assertTrue(result['final_entropy_quadrature_eliminated'])
        for key in ('error_bounds_outward_rounded', 'floating_roundoff_bounded',
                    'certified_decimal_interval', 'physical_higher_G_remainder_bounded',
                    'novelty_established'):
            self.assertFalse(result[key], key)


if __name__ == '__main__':
    unittest.main()
