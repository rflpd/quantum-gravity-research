import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_wall_constraints as subject
import holographic_bulk_scalar_wall as frozen


class WallConstraintTests(unittest.TestCase):
    def test_symbolic(self):
        self.assertTrue(all(subject.symbolic_checks().values()))

    def test_interior_matches_frozen(self):
        for wall in (0.,.04):
            point = (.7,.2,0.)
            b = .3+.8j
            k,g = subject.kernel_jet(point,b,wall)
            self.assertAlmostEqual(k,frozen.wall_kernel(point,b,wall),places=14)
            stress = (2*np.outer(g,g)-np.eye(3)*(np.dot(g,g)-.75*k*k/point[0]**2))/np.sqrt(2)
            np.testing.assert_allclose(stress,frozen.wall_stress(point,b,wall),rtol=1e-13,atol=1e-15)

    def test_wall_limit_and_gap(self):
        k,g = subject.kernel_jet((.04,.2,0.),.3+.8j,.04)
        self.assertEqual(k,0.)
        np.testing.assert_array_equal(g[1:],0.)
        self.assertAlmostEqual(g[0],np.sqrt(.04)/(np.sqrt(2*np.pi)*abs(.2-(.3+.8j))**3))
        with self.assertRaises(ValueError):
            subject.kernel_jet((.04,.2,0.),.2+0j,.04)
        with self.assertRaises(ValueError):
            subject.kernel_jet((.04,.2,0.),.3+.8j,float('nan'))

    def test_source_reflection(self):
        stress = subject.source_stress((.06,.2,0.),.04,32,64)
        self.assertLess(abs(stress[0,2])+abs(stress[1,2]),1e-15)
        self.assertGreater(subject.moments(.2,32,64),0.)


if __name__ == '__main__':
    unittest.main()
