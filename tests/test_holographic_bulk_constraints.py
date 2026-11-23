import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_constraints as constraints


class PreparedConstraintTests(unittest.TestCase):
    def test_source_sheet_and_radius_guards(self):
        for t, r in ((.31, 1.), (0., -1.), (float('nan'), 1.), (0., float('inf'))):
            with self.assertRaises(ValueError):
                constraints.source_jet(t, r)
        with self.assertRaises(ValueError):
            constraints.source_wjet(0., 0.)

    def test_background_physical_curvature(self):
        for r in (.2, .8, 5.):
            np.testing.assert_allclose(constraints.curvature.mixed_ricci(constraints.background(r)),
                                       np.diag([-2., -2., -2., 0.]), atol=1e-13)

    def test_reflection_and_direct_angular_integral(self):
        positive = constraints.source_jet(.17, .8)
        negative = constraints.source_jet(-.17, .8)
        for (a, b), value in positive.items():
            self.assertAlmostEqual(float(value), float((-1)**a*negative[a, b]), places=13)
        self.assertLess(constraints.relative(constraints.angular_control(.17, .8), positive[0, 0]), 1e-12)

    def test_source_radial_derivatives(self):
        t, r, eps = .17, .8, 1e-5
        middle = constraints.source_jet(t, r)
        left, right = constraints.source_jet(t, r-eps), constraints.source_jet(t, r+eps)
        for a, b in ((0, 1), (0, 2), (0, 3), (1, 1), (2, 1)):
            finite = (right[a, b-1]-left[a, b-1])/(2*eps)
            self.assertLess(constraints.relative(finite, middle[a, b]), 2e-8)

    def test_lapse_radial_derivative(self):
        t, r, eps = .17, .8, 1e-5
        j = constraints.source_jet(t, r)
        left, right = constraints.lapse_integrals(t, r-eps), constraints.lapse_integrals(t, r+eps)
        for a in range(5):
            self.assertLess(constraints.relative((right[a]-left[a])/(2*eps),
                                                -r*j[a, 0]/(1+r*r)**2), 1e-8)

    def test_all_components_and_negative_control(self):
        row = constraints.case((.17, .8))
        for key, value in row['relative_error'].items():
            if key != 'zero_metric':
                self.assertLess(value, 1e-8, key)
        self.assertEqual(row['relative_error']['zero_metric'], 1.)
        for value in row['refinements'].values():
            self.assertLess(value, 1e-7)
        j = constraints.source_jet(.17, .8)
        jets = constraints.areal_jets(.8, j, constraints.lapse_integrals(.17, .8))
        # Omitting lapse changes the angular equation even with a radial metric present.
        damaged = jets.reshape(7, 4, 4).copy()
        damaged[:, 1, 1] = 0.
        wrong = constraints.einstein(constraints.curvature.linear_action(
            constraints.background(.8), damaged.ravel()))
        self.assertGreater(constraints.relative(wrong, row['source']), .1)

    def test_regular_center_and_vanishing_boundary_mass(self):
        result = constraints.asymptotics(.17)
        small, larger = result['rows'][:2]
        self.assertLess(abs(larger['mass']/small['mass']-4), 1e-5)
        tail = result['rows'][2:]
        errors = [abs(row['scaled_mass']-result['leading_scaled_mass']) for row in tail]
        self.assertTrue(all(b < a for a, b in zip(errors, errors[1:])))
        self.assertLess(errors[-1]/abs(result['leading_scaled_mass']), .005)

    def test_worker_guard(self):
        for workers in (0, 29):
            with self.assertRaises(ValueError):
                constraints.make_report(workers)


if __name__ == '__main__':
    unittest.main()
