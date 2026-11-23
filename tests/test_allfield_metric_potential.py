"""All-field curved metric boundary term versus scalar-action differentiation."""
import unittest
import mpmath as mp
from scripts import allfield_metric_potential as potential


class AllFieldMetricPotentialTest(unittest.TestCase):
    def test_metric_boundary_matches_action(self):
        for scale in ('1', '5'):
            result = potential.audit(scale)
            with self.subTest(scale=scale):
                self.assertLess(mp.mpf(result['action_error']), mp.mpf('1e-8'))
                self.assertLess(mp.mpf(result['step_error']), mp.mpf('1e-8'))
                self.assertGreater(mp.mpf(result['omission_error']), mp.mpf('1e-6'))


if __name__ == '__main__':
    unittest.main()
