import json
import math
from pathlib import Path
import sys
import unittest
import warnings
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_static_adm as adm


def trial_mass(h, gravity, frequency_tangent, shape_tangent, normalize=True):
    h, gravity = mp.mpf(str(h)), mp.mpf(str(gravity))
    omega = 2*h+gravity*frequency_tangent

    def terms(r):
        f = 1+r*r
        a = f-16*h*gravity
        b = f-16*h*gravity*(1-f**(1-2*h))
        raw = f**(-h)/mp.sqrt(2*mp.pi)
        draw = -2*h*r/f*raw
        mode = raw*(1+gravity*shape_tangent*r*r/f)
        derivative = draw*(1+gravity*shape_tangent*r*r/f)+raw*gravity*shape_tangent*2*r/f**2
        norm = 4*mp.pi*omega*r*mode**2/mp.sqrt(a*b)
        density = omega**2/a*mode**2+b*derivative**2+4*h*(h-1)*mode**2
        return norm, 2*mp.pi*r*density

    norm = mp.quad(lambda r: terms(r)[0], [0, 1, mp.inf]) if normalize else 1
    return mp.quad(lambda r: terms(r)[1], [0, 1, mp.inf])/norm


class StaticADMTests(unittest.TestCase):
    def test_mass_and_energy_identity(self):
        for h in (0.6, 0.75, 1, 1.25, 2):
            with self.subTest(h=h):
                row = adm.mass_shift(h)
                self.assertAlmostEqual(row['ADM_G_coefficient'],
                                       row['published_ADM_G_coefficient'], places=9)
                self.assertAlmostEqual(row['KG_norm'], 1, places=10)
                self.assertAlmostEqual(row['leading_mass'], 2*h, places=9)
                self.assertAlmostEqual(row['energy_identity_residual'], 0, places=9)

    def test_frequency_comparator_not_used_in_mass(self):
        expected = adm.mass_shift(0.75)['ADM_G_coefficient']
        with patch.object(adm, 'frequency_shift', return_value={'frequency_G_coefficient': 123}):
            self.assertEqual(adm.mass_shift(0.75)['ADM_G_coefficient'], expected)

    def test_linearized_constraints(self):
        for h in (0.6, 0.75, 1, 2):
            for r in (0.02, 0.2, 1, 4):
                f, _, _, rho, pressure, a1, b1 = adm.background(r, h)
                dr = 1e-6
                db1 = (adm.background(r+dr, h)[6]-adm.background(r-dr, h)[6])/(2*dr)
                self.assertAlmostEqual(db1+16*math.pi*r*rho, 0, delta=2e-8)
                self.assertAlmostEqual(2*r/f*(a1-b1)+16*math.pi*r*pressure, 0, places=11)

    def test_arbitrary_normalized_trial_tangents(self):
        with mp.workdps(45):
            for h, dw, shape in ((0.75, 0, 0), (0.75, -4.5, 0.4),
                                  (0.75, 3, -0.7), (1, -2, 0.3)):
                with self.subTest(h=h, dw=dw, shape=shape):
                    derivatives = []
                    for step in (mp.mpf('0.0001'), mp.mpf('0.00005')):
                        derivatives.append((trial_mass(h, step, dw, shape)
                                            -trial_mass(h, -step, dw, shape))/(2*step))
                    extrapolated = (4*derivatives[1]-derivatives[0])/3
                    expected = adm.mass_shift(h)['ADM_G_coefficient']
                    self.assertAlmostEqual(float(extrapolated), expected, delta=2e-8)

    def test_normalization_is_essential(self):
        with mp.workdps(40):
            step = mp.mpf('0.00001')
            derivative = (trial_mass(0.75, step, 3, 0, False)
                          -trial_mass(0.75, -step, 3, 0, False))/(2*step)
            self.assertGreater(abs(float(derivative)+2.25), 1)

    def test_invalid_branch(self):
        for h in (0.5, 0, -1, math.nan, math.inf):
            with self.assertRaises(ValueError):
                adm.mass_shift(h)

    def test_near_endpoint_mass_tail(self):
        row = adm.mass_shift(0.500001)
        self.assertAlmostEqual(row['leading_mass'], 1.000002, places=10)
        self.assertAlmostEqual(row['KG_norm'], 1, places=10)

    def test_integration_warning_fails(self):
        def warn(*args, **kwargs):
            warnings.warn('simulated failed quadrature', adm.IntegrationWarning)
            return 0, 0
        with patch.object(adm, 'quad', side_effect=warn):
            with self.assertRaises(adm.IntegrationWarning):
                adm.integrate(lambda x: x)

    def test_frequency_comparator_warning_fails(self):
        def warn(h):
            warnings.warn('simulated comparator quadrature failure', adm.IntegrationWarning)
            return {'frequency_G_coefficient': 0}
        with patch.object(adm, 'frequency_shift', side_effect=warn):
            with self.assertRaises(adm.IntegrationWarning):
                adm.mass_shift(0.75)

    def test_replay_and_scope(self):
        result = adm.build()
        adm.verify(json.loads(adm.OUT.read_text()), result)
        for key in ('frequency_used_to_compute_ADM', 'fitted_coefficient',
                    'full_second_order_metric_constructed', 'full_order_G_entropy',
                    'certified_quadrature', 'novelty_established'):
            self.assertFalse(result[key], key)


if __name__ == '__main__':
    unittest.main()
