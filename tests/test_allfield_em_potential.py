"""Raw third-derivative A action versus all-field covariant EM potential."""
import unittest
import mpmath as mp
from scripts import allfield_em_potential as potential


class AllFieldEMPotentialTest(unittest.TestCase):
    def test_em_boundary_matches_action(self):
        for scale in ('1', '5'):
            result = potential.audit(scale)
            with self.subTest(scale=scale):
                self.assertLess(mp.mpf(result['action_error']), mp.mpf('1e-6'))
                self.assertLess(mp.mpf(result['step_error']), mp.mpf('1e-6'))
                self.assertGreater(mp.mpf(result['ordered_H_omission_error']), mp.mpf('1e-7'))


if __name__ == '__main__':
    unittest.main()
