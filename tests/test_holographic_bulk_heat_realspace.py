import sys
import unittest
from pathlib import Path

import numpy as np
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_heat_realspace as realspace


class HeatRealspaceTests(unittest.TestCase):
    def test_tail_evolution(self):
        z = s.symbols('z', positive=True)
        # A'= -S/z and B'=-z*S for the two upper-limit integrals.
        a, b, source = s.Function('A')(z), s.Function('B')(z), s.Function('S')(z)
        r = (b-z*z*a)/2
        substitutions = {s.diff(a, z, 2): -s.diff(source, z)/z+source/z**2,
                         s.diff(b, z, 2): -source-z*s.diff(source, z),
                         s.diff(a, z): -source/z, s.diff(b, z): -z*source}
        self.assertEqual(s.simplify((s.diff(r, z, 2)-s.diff(r, z)/z).subs(substitutions)-source), 0)

    def test_constraint_decay_excludes_constants(self):
        z, wall, v0, c0, divv0 = s.symbols('z wall v0 c0 divv0', positive=True)
        v = z*v0/wall
        c = c0-(z*z-wall*wall)*divv0/(2*wall)
        self.assertEqual(s.diff(v, z)-v/z, 0)
        self.assertEqual(s.diff(c, z)+z*divv0/wall, 0)

    def test_gaussian_normalization(self):
        for order in (4, 6):
            nodes, weights = realspace.gaussian_nodes(order)
            self.assertAlmostEqual(float(np.sum(weights)), 1.)
            self.assertAlmostEqual(float(np.dot(weights, nodes)), 0.)
            self.assertAlmostEqual(float(np.dot(weights, nodes*nodes)), 1.)

    def test_zero_width_interior_jet(self):
        dx, dy = np.array([.2, .5]), np.array([.1, -.3])
        expected = realspace.unsmoothed_jet(2., dx, dy, .04)
        actual = realspace.smoothed_jet(2., dx, dy, .04, 0., 6)
        for a, b in zip(actual, expected):
            np.testing.assert_allclose(a, b, rtol=1e-14)

    def test_axis_leading_normalization(self):
        np.testing.assert_allclose(realspace.leading_profile((0., 0.)),
                                   2*np.sqrt(2)*np.eye(2)/5, atol=1e-13)


if __name__ == '__main__':
    unittest.main()
