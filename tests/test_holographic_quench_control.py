from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_quench_control as quench


class QuenchTests(unittest.TestCase):
    def test_independent_modular_identity(self):
        for t, center in ((0., 0.), (.5, .7), (1.5, .7)):
            row = quench.observables(1.5, t, center, .2)
            self.assertLess(abs(row['boundary']-row['area']-row['bulk'])/row['boundary'], 1e-9)
            self.assertGreater(row['bulk'], 0)

    def test_centered_hypergeometric(self):
        for delta in (1.5, 2.):
            actual = quench.observables(delta, .5, 0., .2)
            reference = quench.centered_closed(delta, .5, .2)
            for name in ('area', 'bulk'):
                self.assertLess(abs(actual[name]/reference[name]-1), 1e-9)

    def test_wave_and_stress(self):
        for row in quench.wave_controls():
            self.assertLess(row['wave_relative_residual'], 1e-30)
            self.assertLess(row['stress_relative_difference'], 1e-12)

    def test_state_norm_and_energy(self):
        for row in quench.state_controls():
            self.assertLess(row['kg_norm_error'], 1e-10)
            self.assertLess(row['boundary_norm_error'], 1e-10)
            self.assertLess(row['energy_error'], 1e-10)

    def test_unfitted_coefficient(self):
        self.assertEqual(quench.coefficient_algebra(), '0')
        prediction = quench.small_interval_prediction(1.5, 0., 0., .05)
        self.assertAlmostEqual(prediction['c2'], -1.)
        actual = quench.bulk_modular(1.5, 0., 0., .05)
        self.assertLess(abs(actual-prediction['corrected']), abs(actual-prediction['leading'])/5)

    def test_scale_and_reflection(self):
        base = quench.observables(1.5, .5, .7, .2)
        scaled = quench.observables(1.5, 1., 1.4, .4, alpha=2.)
        reflected = quench.observables(1.5, -.5, -.7, .2)
        self.assertLess(quench.relative_change(base, scaled), 1e-9)
        self.assertLess(quench.relative_change(base, reflected), 1e-9)

    def test_domain_rejection(self):
        for delta, radius, alpha in ((1., .1, 1.), (1.5, .5, 1.), (1.5, .1, 0.)):
            with self.assertRaises(ValueError):
                quench.observables(delta, 0., 0., radius, alpha)


if __name__ == '__main__':
    unittest.main()
