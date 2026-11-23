import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_radial_metric as subject


class RadialMetricTests(unittest.TestCase):
    def test_exact_operator(self):
        self.assertTrue(all(subject.symbolic_checks().values()))

    def test_wall_data(self):
        q,p,_ = subject.metric_jets(.04,.2,.03,ns=32,nphi=64,order=8)
        np.testing.assert_array_equal(q,0.)
        tzz = subject.wall_source.source_stress((.04,.2,.03),.04,32,64)[0,0]
        self.assertAlmostEqual(np.trace(p)/(-16*np.pi*.04*tzz),1.,places=12)

    def test_radial_derivative(self):
        point = np.array([.08,.2,.03])
        def jets(z):
            return subject.metric_jets(z,*point[1:],ns=32,nphi=64,order=16)
        h = 1e-5
        center = jets(point[0])
        numerical = (jets(point[0]+h)[:2]-jets(point[0]-h)[:2])/(2*h)
        np.testing.assert_allclose(numerical,center[1:],rtol=2e-7,atol=1e-12)

    def test_domain(self):
        for point in ((.03,.2,0.),(.08,.2,.3),(float('nan'),.2,0.)):
            with self.assertRaises(ValueError):
                subject.metric_jets(*point)


if __name__ == '__main__':
    unittest.main()
