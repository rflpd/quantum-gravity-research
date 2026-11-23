from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import cubic_axial_response_control as cubic
import local_axial_series as series
import quartic_response_control as quartic
import quartic_horizon_refinement as horizon
import quartic_gr_global_control as gr


class CubicResponseTests(unittest.TestCase):
    def test_generic_series_preserves_quartic_controls(self):
        arrays,_=quartic.prepared_operator()
        omega=.375-.09j
        for b in (-.001,0,.001):
            np.testing.assert_allclose(series.outgoing(arrays,omega,16,b),quartic.outgoing(omega,16,b),rtol=1e-12,atol=1e-12)
            p,c=series.horizon(arrays,omega,6,b)
            expected_p,expected=horizon.horizon_coefficients(omega,b,6)
            self.assertEqual(p,expected_p)
            np.testing.assert_allclose(c,expected,rtol=1e-12,atol=1e-12)

    def test_zero_coupling_outgoing_is_gr(self):
        omega=.375-.09j
        for direction in ('d58','d9','d10'):
            arrays,_=cubic.prepared(direction)
            np.testing.assert_allclose(series.outgoing(arrays,omega,16,0),gr.outgoing_coefficients(omega,2,16),rtol=1e-12,atol=1e-12)

    def test_null_direction_roots(self):
        base=dict(match=3.,epsilon=.01,length=60.,angle=.7,order=16,rtol=2e-11,direction='d58')
        roots=[gr.solve_case({**base,'coupling':sign*1e-5},cubic.mismatch) for sign in (-1,1)]
        self.assertTrue(all(r['root_success'] for r in roots))
        derivative=(complex(*roots[1]['omega'])-complex(*roots[0]['omega']))/(2e-5)
        self.assertLess(abs(derivative),1e-4)

    def test_invalid_direction_rejected(self):
        with self.assertRaises(ValueError):
            cubic.prepared('quartic')


if __name__=='__main__':
    unittest.main()
