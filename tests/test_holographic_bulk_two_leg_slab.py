import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_two_leg_slab as slab


class TwoLegSlabTests(unittest.TestCase):
    def fields(self,value,operator):
        return slab.encode((value,np.zeros((3,3,3)),operator))

    def test_two_independent_source_terms(self):
        row = dict(point=[.06,1.95,.5],axis=-1,side=0,weight=1,
            fields=dict(A=self.fields(np.eye(3),2*np.eye(3)),
                        R=self.fields(3*np.eye(3),5*np.eye(3))),H=slab.base.packed(np.eye(3)))
        result = slab.observables(row,'reference')
        inv = 1/slab.base.fold.ward.metric(np.asarray(1.95))
        norm = 1.95*np.sum(inv**2)
        np.testing.assert_allclose(result[:3],[5*norm,6*norm,norm])

    def test_face_cancellation_does_not_hide_error(self):
        report = dict(scale=1.,volumes=slab.base.packed(np.zeros(3)),
            face_sum=slab.base.packed(0j),faces={'0:0':slab.base.packed(0j),'0:1':slab.base.packed(0j)})
        other = dict(report,faces={'0:0':slab.base.packed(1j),'0:1':slab.base.packed(-1j)})
        result = slab.integral_difference(other,report)
        self.assertEqual(result['aggregate'],0)
        self.assertEqual(result['maximum'],1)

    def test_field_roundtrip(self):
        fields = (np.eye(3)*1j,np.ones((3,3,3)),np.eye(3)*2)
        for a,b in zip(fields,slab.decode(slab.encode(fields))):
            np.testing.assert_array_equal(a,b)


if __name__ == '__main__':
    unittest.main()
