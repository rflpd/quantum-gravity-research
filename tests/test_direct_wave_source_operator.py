"""Algebra checks only; these do not establish a physical waveform."""
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_plunge import constants
from direct_wave_source_operator import coefficients, apply_full, apply_reduced


class SourceOperatorTest(unittest.TestCase):
    def test_elimination_using_radial_equation(self):
        rng = np.random.default_rng(260926)
        count = 0
        for a in (0, .5, .7, .9):
            c = constants(a)
            for gap in (.001, .01, .1, .5):
                r = c['rp']+gap
                for omega in (-1.3, -.2, .05, .4, 1.5):
                    # Arbitrary angular inputs test the algebra, not eigenfunctions.
                    lam = rng.uniform(1, 8)
                    s0, s1 = rng.normal(size=2)
                    values = coefficients(r, a, c['energy'], c['angular'], omega, 2, lam, s0, s1)
                    radial, first = rng.normal(size=2)+1j*rng.normal(size=2)
                    delta = r*r-2*r+a*a
                    k = (r*r+a*a)*omega-2*a
                    potential = (k*k+4j*(r-1)*k)/delta-8j*omega*r-lam
                    second = (2*(r-1)*first-potential*radial)/delta
                    full = apply_full(values, radial, first, second)
                    reduced = apply_reduced(values, radial, first)
                    self.assertLess(abs(full-reduced)/max(abs(full), abs(reduced), 1e-20), 1e-10)
                    count += 1
        self.assertEqual(count, 80)

    def test_forbidden_region_rejected(self):
        c = constants(.7)
        with self.assertRaises(ValueError):
            coefficients(c['ri']*1.1, .7, c['energy'], c['angular'], .4, 2, 4, 1, 0)


if __name__ == '__main__':
    unittest.main()
