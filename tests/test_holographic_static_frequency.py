import copy
import json
import math
from pathlib import Path
import sys
import unittest

from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_static_frequency as frequency


def metric_rayleigh(h, gravity):
    def integrands(r):
        f = 1+r*r
        a = f-16*h*gravity
        b = (1+16*h*gravity/f*(1-f**(1-2*h)))/f
        mode, derivative = f**(-h), -2*h*r*f**(-h-1)
        p, q, w = r*math.sqrt(a/b), 4*h*(h-1)*r*math.sqrt(a*b), r*math.sqrt(b/a)
        return p*derivative**2+q*mode**2, w*mode**2
    numerator = quad(lambda r: integrands(r)[0], 0, math.inf,
                     epsabs=5e-14, epsrel=5e-14, limit=300)[0]
    denominator = quad(lambda r: integrands(r)[1], 0, math.inf,
                       epsabs=5e-14, epsrel=5e-14, limit=300)[0]
    return math.sqrt(numerator/denominator)


class StaticFrequencyTests(unittest.TestCase):
    def test_published_benchmark(self):
        for h in (0.6, 0.75, 1, 1.25, 2):
            with self.subTest(h=h):
                row = frequency.frequency_shift(h)
                self.assertAlmostEqual(row['frequency_G_coefficient'],
                                       row['published_frequency_G_coefficient'], places=9)
                self.assertAlmostEqual(row['radial_integrals'][3], 1/(4*h), places=10)

    def test_unperturbed_radial_equation(self):
        for h in (0.6, 0.75, 1, 2):
            self.assertAlmostEqual(metric_rayleigh(h, 0), 2*h, places=10)

    def test_independent_metric_first_variation(self):
        for h in (0.6, 0.75, 1, 2):
            for step in (2e-6, 1e-6):
                with self.subTest(h=h, step=step):
                    numerical = (metric_rayleigh(h, step)-metric_rayleigh(h, -step))/(2*step)
                    reference = frequency.frequency_shift(h)['frequency_G_coefficient']
                    self.assertAlmostEqual(numerical/reference, 1, delta=2e-8)

    def test_frequency_is_not_ADM(self):
        row = frequency.frequency_shift(0.75)
        self.assertEqual(row['frequency_G_coefficient'], -4.5)
        self.assertEqual(row['published_ADM_G_coefficient'], -2.25)

    def test_invalid_branch(self):
        for h in (0.5, 0, -1, math.inf, math.nan):
            with self.assertRaises(ValueError):
                frequency.frequency_shift(h)

    def test_replay_and_scope(self):
        result = frequency.build()
        frequency.verify(json.loads(frequency.OUT.read_text()), result)
        for key in ('certified_quadrature', 'independently_reproduced_ADM',
                    'full_order_G_entropy', 'novelty_established'):
            self.assertFalse(result[key], key)

    def test_mutated_report_rejected(self):
        original = frequency.build()
        for key in ('frequency_G_coefficient', 'published_ADM_G_coefficient'):
            changed = copy.deepcopy(original)
            changed['rows'][0][key] += 0.1
            with self.assertRaises(AssertionError):
                frequency.verify(original, changed)


if __name__ == '__main__':
    unittest.main()
