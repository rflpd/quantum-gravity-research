import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_scalar_wall as wall
import holographic_bulk_point_split as split


class ScalarWallTests(unittest.TestCase):
    def test_symbolic(self):
        self.assertTrue(all(wall.symbolic_checks()['identities'].values()))

    def test_zero_wall_matches(self):
        point,b = (.8,.2,-.3),.1-.1j
        self.assertAlmostEqual(float(wall.wall_kernel(point,b,0)),split.kernel_jet(point,b)[0],places=14)
        np.testing.assert_allclose(wall.wall_stress(point,b,0),split.stress(point,b,0),rtol=1e-13)

    def test_finite_wall_not_tt(self):
        trace = .8**2*np.trace(wall.wall_stress((.8,.2,0.),.1-.7j,.04))
        self.assertGreater(abs(trace),1e-8)

    def test_robin_derivative(self):
        self.assertLess(max(r['relative_errors'][-1] for r in wall.fourier_controls()),1e-6)

    def test_domain(self):
        for point,zeta in (((.1,0,0),.1),((.1,0,0),.2),((1.,0,0),-.1)):
            with self.assertRaises(ValueError):
                wall.wall_kernel(point,0j,zeta)


if __name__ == '__main__':
    unittest.main()
