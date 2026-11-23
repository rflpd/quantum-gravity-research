import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_initial_commutator_refined as refined


class RefinedInitialCommutatorTests(unittest.TestCase):
    def test_density_extended_precision_and_support(self):
        t = np.array([0., .4, .6, 1.], dtype=np.longdouble)
        result = refined.density(t, 128)
        self.assertEqual(result.dtype, np.dtype(np.longdouble))
        self.assertEqual(result[0], 0.)
        self.assertEqual(result[-1], 0.)
        np.testing.assert_allclose(result, refined.base.source_density(np.array(t, float), 128), rtol=1e-13, atol=1e-18)

    def test_light_cone_crossings(self):
        r, b = 2., 2.
        for angle in refined.angular_breaks(r, b)[1:-1]:
            d = np.sqrt(1+r*r)+r*np.cos(angle)
            distance = np.hypot(1/d, r*np.sin(angle)/d-b)
            self.assertLess(min(abs(distance-s) for s in refined.TIMES), 1e-12)
        self.assertIn(2., refined.b_breaks(2.))

    def test_source_rule_restored_after_failure(self):
        original = refined.base.probe.source_rule
        with patch.object(refined.base.probe, 'plane_jet', side_effect=RuntimeError('control')):
            with self.assertRaisesRegex(RuntimeError, 'control'):
                refined.single_source_average(2., 2.)
        self.assertIs(refined.base.probe.source_rule, original)

    def test_prearrival_support(self):
        np.testing.assert_array_equal(refined.exact_initial(.8, 32, 32), np.zeros(11))

    def test_center_jacobi_moment(self):
        values = refined.base.lapse_modes(0., 32, 64)
        k = np.arange(33)
        energy, weight = 3+2*k, (k+1)*(k+2)/2
        expected = 3*weight/(energy*(energy**2-4))
        np.testing.assert_allclose(values, expected, rtol=1e-10, atol=1e-13)

    def test_independent_refinement_axes(self):
        rows = refined.CONFIGURATIONS
        self.assertEqual(rows[0][1], rows[2][1])
        self.assertEqual(rows[1][0], rows[2][0])
        self.assertLess(rows[0][0], rows[2][0])
        self.assertLess(rows[1][1], rows[2][1])

    def test_lapse_not_forced_zero(self):
        b2 = refined.base.direct_moment(2)
        self.assertGreater(27*np.pi/(16*np.sqrt(2))*b2.real, .02)
        self.assertGreater(27*np.pi/(8*np.sqrt(2))*b2.imag, .07)

    def test_unresolved_grid_rejected(self):
        with self.assertRaises(ValueError):
            refined.moments(64, 64)


if __name__ == '__main__':
    unittest.main()
