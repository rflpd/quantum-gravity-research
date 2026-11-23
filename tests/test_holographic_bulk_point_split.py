import sys
import json
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_point_split as split


class PointSplitTests(unittest.TestCase):
    def test_trace(self):
        point = (.8,.2,-.3)
        for eps in (.04,.1,.2):
            for angle in (0.,.7,1.5):
                trace = point[0]**2*np.trace(split.stress(point,.1-.1j,eps,angle))
                expected = split.trace_closed(point,.1-.1j,eps,angle)
                self.assertGreater(trace,0)
                np.testing.assert_allclose(trace,expected,rtol=1e-11,atol=1e-14)

    def test_coincident_tensor(self):
        point,b = (.8,.2,-.3),.1-.1j
        z,x,y = point
        den = z*z+abs(x+1j*y-b)**2
        n = np.array([1/z-2*z/den,-2*(x-b.real)/den,-2*(y-b.imag)/den])
        h = 4*(z/den)**3*(3*np.outer(n,n)-np.eye(3)/z**2)
        np.testing.assert_allclose(split.stress(point,b,0),3*h/(16*np.pi*np.sqrt(2)),rtol=1e-13)

    def test_source_map(self):
        for s,phi in ((.5,.2),(1.,np.pi/3),(1.5,2.)):
            zc = np.exp(-s-.5+1j*phi)
            w = 1j*(zc-1)/(zc+1)
            omega = 2*abs(zc)/abs(1+zc)**2
            expected = omega*np.exp(-s-1/s-1/(2-s))/(2*np.pi)
            self.assertAlmostEqual(float(split.plane_source(w)),expected,places=14)
            self.assertAlmostEqual(float(split.plane_source(w.conjugate())),expected,places=14)

    def test_ward(self):
        self.assertTrue(split.ward_identity()['exact'])
        self.assertLess(abs(split.ward_average(.1,128)),1e-10)

    def test_small_ratio(self):
        lam = 1e-3
        np.testing.assert_allclose(split.chi_parameter(lam)[0]/lam**2,
            9/(16*np.sqrt(2)),rtol=1e-6)

    def test_report_serializes(self):
        result = json.loads(json.dumps(split.make_report()))
        self.assertEqual(len(result['gates']),7)


if __name__ == '__main__':
    unittest.main()
