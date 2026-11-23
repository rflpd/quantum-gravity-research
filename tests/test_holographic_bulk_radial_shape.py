import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_radial_shape as subject


class RadialShapeTests(unittest.TestCase):
    def test_smear_constants(self):
        for kind in ('exponential', 'gamma2'):
            c0, m1 = subject.constants(kind)
            self.assertAlmostEqual(quad(lambda u: subject.smear(u, kind), 0, np.inf)[0], 1., places=11)
            self.assertAlmostEqual(quad(lambda u: subject.smear(u, kind)**2, 0, np.inf)[0], c0, places=11)
            self.assertAlmostEqual(quad(lambda u: u*subject.smear(u, kind)**2, 0, np.inf)[0], m1, places=11)

    def test_uniform_heat_coefficients(self):
        ell = .16
        expected = np.array([1., 2.])/(2*np.sqrt(np.pi)*ell)
        np.testing.assert_allclose(subject.heat_constants(ell, 0., 96), expected, rtol=1e-13)

    def test_contact_not_same_as_finite_part(self):
        row = subject.sphere(1., .0001, 'exponential')
        self.assertLess(abs(row['first_order_subtracted']+1), .001)
        self.assertLess(abs(row['wrong_subtracted']+1.5), .001)


if __name__ == '__main__':
    unittest.main()
