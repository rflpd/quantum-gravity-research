import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_source_field as field


class SourceFieldTests(unittest.TestCase):
    def test_kernel_derivatives(self):
        point = np.array([.2,2.4,.35])
        tau = np.array([1.2,2.7,4.6])
        analytic = field.kernel_jet(point,.15,tau)
        for axis in range(3):
            shift = np.eye(3)[axis]*1e-5
            numerical = (field.kernel_jet(point+shift,.15,tau)[:,0]
                -field.kernel_jet(point-shift,.15,tau)[:,0])/(2e-5)
            np.testing.assert_allclose(numerical,analytic[:,axis+1],rtol=1e-8,atol=1e-12)

    def test_root_identity(self):
        for point in field.POINTS+((1.8,2.,.4),):
            for yb in (-.7,0.,.6):
                tau = np.array([1.2,2.7,4.6])
                np.testing.assert_allclose(field.root_modular(point,yb,tau),
                    2*np.pi*field.kernel_jet(point,yb,tau)[:,1],rtol=1e-10,atol=1e-12)

    def test_domain(self):
        for point in ((0.,1.,0.),(0.,.9,0.),(np.nan,2.,0.)):
            with self.assertRaises(ValueError):
                field.kernel_jet(point,0.,np.array([1.5]))

    def test_reflected_preparation(self):
        value = field.integrate((0.,1.95,.5),32,12)
        self.assertLess(abs(value[1]),1e-12)
        self.assertLess(abs(value[4]),1e-12)


if __name__ == '__main__':
    unittest.main()
