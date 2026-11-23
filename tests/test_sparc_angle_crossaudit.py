import unittest
from unittest.mock import patch
import numpy as np
from scripts.sparc_angle_crossaudit import audit


class CrossAuditTests(unittest.TestCase):
    def test_stable_but_biased_result_fails(self):
        with patch('scripts.sparc_angle_crossaudit.integrate_order',return_value={'log_integral':-9.}):
            result=audit(('test',np.ones((2,8)),[20.,4.,60.,5.],-10.))
        self.assertEqual(result['status'],'cross_failure')
        self.assertEqual(result['angle_refinement'],0.)

    def test_agreement_passes(self):
        with patch('scripts.sparc_angle_crossaudit.integrate_order',return_value={'log_integral':-10.}):
            result=audit(('test',np.ones((2,8)),[20.,4.,60.,5.],-10.))
        self.assertEqual(result['status'],'pass')

    def test_exception_retained(self):
        with patch('scripts.sparc_angle_crossaudit.integrate_order',side_effect=ValueError('test failure')):
            result=audit(('test',np.ones((2,8)),[20.,4.,60.,5.],-10.))
        self.assertEqual(result['status'],'exception')
        self.assertIn('test failure',result['error'])
