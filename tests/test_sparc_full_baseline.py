import unittest
from unittest.mock import patch
import numpy as np
from scripts.sparc_full_baseline import evaluate


class FullBaselineTests(unittest.TestCase):
    def job(self):
        return ('test', np.ones((2,8)), [20.,4.,60.,5.])

    def test_failed_joint_does_not_run_axes(self):
        with patch('scripts.sparc_full_baseline.run', return_value={'refinement_gate':False}), \
             patch('scripts.sparc_full_baseline.axis_check') as axes:
            result = evaluate(self.job())
        self.assertEqual(result['status'], 'joint_failure')
        axes.assert_not_called()

    def test_axis_failure_is_preserved(self):
        with patch('scripts.sparc_full_baseline.run', return_value={'refinement_gate':True}), \
             patch('scripts.sparc_full_baseline.axis_check', return_value={'refinement_gate':False}):
            result = evaluate(self.job())
        self.assertEqual(result['status'], 'axis_failure')
        self.assertFalse(result['numerical_qualified'])

    def test_empty_data_outcome_preserved(self):
        result = evaluate(('empty', np.empty((0,8)), [20.,4.,60.,5.]))
        self.assertEqual(result['status'], 'exception')
        self.assertEqual(result['points'], 0)
        self.assertEqual(result['galaxy'], 'empty')
