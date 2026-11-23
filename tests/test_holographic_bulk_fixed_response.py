import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_fixed_response as fixed


class FixedResponseTests(unittest.TestCase):
    def test_raw_contraction(self):
        point = (.06,1.95,.5)
        points = np.array([[.02,1.84,.43],[.09,2.02,.56]])
        tensor = np.array([[[.3,.2,-.1],[.2,.7,.4],[-.1,.4,-.2]]]*2)
        geo = fixed.base.fold.join.invariant_geometry(tuple(points.T),.08,point)
        z = geo[0]
        coeff = fixed.base.fold.kernel.raw_coefficients(z,*fixed.base.fold.kernel.closed_derivatives((1+z)/2))
        result = fixed.lower_contraction(point,points,tensor,.08)
        for i,j in fixed.base.LEGS:
            expected = np.sum(fixed.base.fold.kernel.raw_tensor(coeff,geo,(i,j))*tensor,axis=(-2,-1))
            np.testing.assert_allclose(result[:,i,j],expected,rtol=1e-12,atol=1e-11)

    def test_real_symmetric_response(self):
        value = fixed.response((.06,1.95,.5),.12,4,64)
        self.assertTrue(np.isrealobj(value))
        np.testing.assert_allclose(value,value.T,rtol=1e-12,atol=1e-12)

    def test_invalid_regulator(self):
        for epsilon in (0.,-.1,float('nan')):
            with self.assertRaises(ValueError):
                fixed.response((.06,1.95,.5),epsilon,3,64)

    def test_directed_faces(self):
        for axis in range(3):
            points,tensor = fixed.source_data(3,64,(axis,0))
            np.testing.assert_allclose(points[:,axis],fixed.base.probe.BOX[axis][0])
            self.assertTrue(np.all(np.isfinite(tensor)))


if __name__ == '__main__':
    unittest.main()
