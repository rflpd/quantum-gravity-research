import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_projector_source as source


class ProjectorSourceTests(unittest.TestCase):
    def test_cache_field_shapes_and_reuse(self):
        point = np.array([[.05,1.9,.5]])
        fields = source.cache_block((point,0))
        self.assertEqual(fields.shape,(1,45))
        a,da,q = source.base.operator_jet(lambda p:source.base.cap_response(p,*source.CAP_CONFIG),point[0],source.STEP)
        np.testing.assert_array_equal(fields[0],np.concatenate((a.ravel(),da.ravel(),q.ravel())))
        first = source.evaluate_block((0,point,np.ones(1),fields,256))
        second = source.evaluate_block((0,point,np.ones(1),fields,384))
        self.assertTrue(np.all(np.isfinite(first)))
        self.assertTrue(np.all(np.isfinite(second)))

    def test_per_face_changes_not_hidden_by_sum(self):
        pack = source.base.packed
        a = dict(volume=pack(1.),face_sums=pack(np.array([1.,2.,3.])),
                 faces={'0:0':pack(np.array([1.,2.,3.])), '0:1':pack(np.zeros(3))})
        b = dict(volume=a['volume'],face_sums=a['face_sums'],
                 faces={'0:0':pack(np.array([1.,3.,3.])), '0:1':pack(np.array([0.,-1.,0.]))})
        changes = source.differences(a,b,1.)
        self.assertEqual(changes['aggregate'],0.)
        self.assertEqual(changes['max_face'],1.)


if __name__ == '__main__':
    unittest.main()
