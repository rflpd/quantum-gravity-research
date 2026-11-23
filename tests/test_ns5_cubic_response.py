from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_cubic_response as control
import audit_ns5_cubic_response as audit


class NS5CubicTests(unittest.TestCase):
    def test_hierarchy_and_boundary_algebra(self):
        self.assertTrue(control.symbolic()['all_zero'])

    def test_profile_derivatives(self):
        points, h = np.array([.13, .21, .27, .37]), 1e-6
        for leg in (0, 1):
            derivative = (control.profiles(points+h, leg)[0]-control.profiles(points-h, leg)[0])/(2*h)
            np.testing.assert_allclose(derivative, control.profiles(points, leg)[1], atol=1e-6)

    def test_origin_symplectic_form(self):
        for leg in (0, 1):
            self.assertAlmostEqual(control.boundary_form((0, 0), leg), 1., places=11)

    def test_canonical_correction_refines(self):
        for leg in (0, 1):
            coarse = control.canonical_form_error(np.array([.02, .01]), leg)
            fine = control.canonical_form_error(np.array([.01, .005]), leg)
            self.assertLess(abs(fine), abs(coarse))

    def test_focusing_jets_start_at_zero(self):
        for leg in (0, 1):
            z, dz = control.boundary_jets(np.array([0, .05]), leg)
            np.testing.assert_allclose(z, 0, atol=1e-15)
            np.testing.assert_allclose(dz, 0, atol=1e-15)

    def test_original_profile_evolution_unchanged(self):
        generalized = control.nonlinear(48, np.array([.02, 0, -.02, 0]))
        original, _ = control.base.nonlinear(48, .02, -.02)
        np.testing.assert_allclose(generalized, original, atol=1e-12)

    def test_symmetric_tensor_contraction(self):
        direction = (1., 2., 3., 4.)
        self.assertAlmostEqual(control.contract(np.ones(20), direction), sum(direction)**3)

    def test_mixed_geometry_reproduces_parent(self):
        result = control.hierarchy(48)
        parent = control.base.mixed_response(48)
        index = control.PAIRS.index((0, 2))
        self.assertAlmostEqual(result['geometry_x'][index], parent['mixed_x'], places=12)

    def test_boundary_pullback_finite_variation(self):
        for leg in (0, 1):
            result = audit.boundary_check(2048, leg)
            self.assertLess(result['error'], 1e-5)


if __name__ == '__main__':
    unittest.main()
