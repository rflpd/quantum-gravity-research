import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_full_window as window


class FullWindowTests(unittest.TestCase):
    def test_radial_identity_and_front_moments(self):
        algebra=window.symbolic()
        self.assertEqual(algebra['normal_radial_identity'],'0')
        self.assertEqual(algebra['moments'],[dict(nu=1,values=['0','pi/2']),
                                            dict(nu=2,values=['0','0','pi/4'])])

    def test_actual_source_window(self):
        result=window.window_controls()
        self.assertGreater(len(result['null_pairs']),4)
        for row in result['null_pairs']:
            self.assertEqual(row['selected'],row['future'])
            self.assertGreaterEqual(abs(row['gap'])+1e-12,row['minimum_gap'])
            self.assertLess(abs(row['null_residual']),1e-12)
        self.assertEqual(result['advanced'],0)
        self.assertGreater(abs(result['global_commutator']),1e-4)

    def test_stable_normal_stress_and_jets(self):
        for row in window.local_controls():
            self.assertLess(row['relative_error'],1e-6)
            self.assertLess(max(row['derivative_relative_errors']),1e-5)

    def test_bump_and_validation(self):
        values=np.array([.6,.72,.95,1.1,1.28,1.4])
        np.testing.assert_allclose(window.bump(values,1.)[:,:5],
                                   window.probe.bump_jet(values,1.,.3),rtol=1e-13,atol=1e-12)
        with self.assertRaises(ValueError):
            window.normal_jet((0.,0.,2.))


if __name__=='__main__':
    unittest.main()
