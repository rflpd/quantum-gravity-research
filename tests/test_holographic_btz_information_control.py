from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_btz_information_control as control


class HolographicTests(unittest.TestCase):
    def test_thermal_marginals_and_joint_phase(self):
        zero = control.finite_state(.7, 0.)
        evolved = control.finite_state(.7, 1.3)
        self.assertLess(evolved['marginal_error'], 1e-12)
        self.assertAlmostEqual(zero['entropy'], evolved['entropy'], places=12)
        self.assertGreater(abs(zero['joint'][0]-evolved['joint'][0]), .1)
        self.assertLess(evolved['joint_error'], 1e-12)

    def test_mixture_is_not_a_pure_entangled_state(self):
        result = control.finite_state(.7, 0.)
        self.assertAlmostEqual(result['pure_purity'], 1., places=12)
        self.assertLess(result['mixture_purity'], .8)
        self.assertEqual(result['mixture_joint'], [0., 0.])
        self.assertEqual(result['cross_commutator_norm'], 0.)

    def test_embedding_has_correct_metric(self):
        point = control.embedding(8., 3., .2, .1, 1)
        self.assertAlmostEqual(control.inner(point, point), -1., places=10)
        self.assertLess(control.induced_metric_fixture(3., 8., .2, .1), 1e-12)

    def test_geodesic_direct_integral(self):
        result = control.path_fixture(3., 8., 1.5, .3)
        self.assertLess(result['disagreement'], 1e-8)
        self.assertLess(result['hyperboloid_error'], 1e-8)

    def test_future_directed_time_sum(self):
        self.assertAlmostEqual(control.length(16., 3., 1., 2., .2),
                               control.length(16., 3., 0., 3., .2), places=10)
        self.assertAlmostEqual(control.length(16., 3., 1., -1., .2),
                               control.length(16., 3., 0., 0., .2), places=10)

    def test_single_image_dictionary(self):
        beta, time, d = 3., 1.5, 2.
        expected = 2*np.log(np.cosh(np.pi*time/beta))
        actual = -np.log(control.normalized_correlation(beta, d, time, 0., 0))/d
        self.assertAlmostEqual(actual, expected, places=12)

    def test_full_images_break_single_effective_length(self):
        values = [-np.log(control.normalized_correlation(3., d, 6., 0., 12))/d for d in (2., 5.)]
        self.assertGreater(abs(values[0]-values[1]), 1e-3)

    def test_invalid_exterior(self):
        with self.assertRaises(ValueError):
            control.embedding(1., 3., 0., 0., 1)


if __name__=='__main__':
    unittest.main()
