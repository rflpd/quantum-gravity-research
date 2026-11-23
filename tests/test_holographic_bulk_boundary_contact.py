import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_boundary_contact as boundary


class BoundaryContactTests(unittest.TestCase):
    def test_symbolic(self):
        self.assertTrue(all(boundary.symbolic_checks()['identities'].values()))

    def test_vacuum_boundary(self):
        np.testing.assert_allclose(boundary.nonlinear_boundary((.8,.2,.4),0),0,atol=1e-15)

    def test_nonlinear_geometry(self):
        self.assertLess(max(r['relative_errors'][-1] for r in boundary.geometry_rows()),1e-6)

    def test_noncommuting_contact(self):
        for row in boundary.matrix_rows():
            self.assertGreater(row['commutator'],0)
            self.assertLess(row['relative_error'],1e-12)
            self.assertGreater(np.linalg.norm(row['residual']),0)


if __name__=='__main__':
    unittest.main()
