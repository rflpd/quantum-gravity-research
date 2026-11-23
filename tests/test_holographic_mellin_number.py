import json
import math
from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, loggamma
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_mellin_number as mellin


class MellinNumberTests(unittest.TestCase):
    def test_mack_polynomial_and_moving_pole(self):
        H, t = sp.symbols('H t')
        original = (2*H-t-3)*(2*H-t-1)/(8*H*(1-2*H))
        original -= (-2*H*t*t-4*H*t-2*H+t*t+4*t+3)/(8*H)
        simplified = t*(H-1)*(t+2)/(2*(2*H-1))
        self.assertEqual(sp.factor(original-simplified), 0)
        self.assertEqual(sp.factor(simplified.subs(t, 2*H-2)), 2*H*(H-1)**2/(2*H-1))

    def test_pinch_residue_and_limit(self):
        for D in (1.2, 1.5, 2.5):
            for H in (1.05, 1.01, 1.000001):
                expected = -4*D**2*math.pi**(1-H)*gamma(H)/(2*H-1)
                self.assertAlmostEqual(mellin.leading_pinch_residue(D, H), expected, places=11)
            self.assertLess(abs(mellin.leading_pinch_residue(D, 1.000001)+4*D**2), 1e-3)

    def test_barnes_normalization(self):
        for D in (1.2, 1.5, 2.5):
            for c in (0.5, 1):
                def integrand(y):
                    t = c+1j*y
                    return float(np.exp(2*loggamma(t/2)+2*loggamma(D-t/2)).real/math.pi)
                integral = quad(integrand, 0, np.inf, epsabs=1e-11, epsrel=1e-11)[0]
                self.assertAlmostEqual(integral, 2*gamma(D)**4/gamma(2*D), places=10)

    def test_contour_deformation_sign(self):
        left = mellin.contour_projection(1.5, 1.05, 256, 0.05)
        right = mellin.contour_projection(1.5, 1.05, 256, 1)
        self.assertEqual(left['crossed_residue'], 0)
        self.assertLess(right['crossed_residue'], 0)
        self.assertAlmostEqual(left['projection'], right['projection'], places=10)
        self.assertGreater(abs(left['projection']+right['contour_integral']), 7)

    def test_cutoff_diagnostic_and_limit_trend(self):
        for D in (1.2, 1.5, 2.5):
            errors = []
            for eta in (0.05, 0.01, 0.002):
                low = mellin.contour_projection(D, 1+eta, 128)['projection']
                high = mellin.contour_projection(D, 1+eta, 256)['projection']
                self.assertLess(abs(high-low), 1e-5)
                errors.append(abs(high-mellin.limit_terms(D)['total']))
            self.assertGreater(errors[0], errors[1])
            self.assertGreater(errors[1], errors[2])

    def test_limit_and_invalid_direct_substitution(self):
        terms = mellin.limit_terms(1.5)
        self.assertEqual(terms['pinch'], -9)
        self.assertEqual(terms['regular'], 4.5)
        self.assertEqual(terms['total'], -4.5)
        for D, H, count in ((1, 1.01, 10), (1.5, 1, 10), (1.5, 1.6, 10), (1.5, 1.01, 0)):
            with self.assertRaises(ValueError):
                mellin.pole_data(D, H, count)
        with self.assertRaises(ValueError):
            mellin.contour_projection(1.5, 1.05, real_part=0.1)

    def test_report_replay_and_scope(self):
        result = mellin.build()
        mellin.verify_report(json.loads(mellin.OUT.read_text()), result)
        for key in ('finite_sum_error_certified', 'full_identical_real_scalar_channels_projected',
                    'independent_bulk_entropy_computed', 'novelty_established'):
            self.assertFalse(result[key], key)


if __name__ == '__main__':
    unittest.main()
