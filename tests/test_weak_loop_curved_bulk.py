"""Independent scalar-density Euler pairing versus covariant current."""
import unittest
from unittest.mock import patch
import mpmath as mp
from scripts import weak_loop_curved_bulk as bulk


class CurvedBulkTest(unittest.TestCase):
    def test_curved_bulk_green_identity(self):
        with mp.workdps(45):
            result = bulk.audit(mp.mpf('0.4'))
            self.assertLess(abs(result['residual']), mp.mpf('1e-30'))
            self.assertGreater(abs(result['divergence']), mp.mpf('1e-8'))
            self.assertGreater(abs(result['omission_residual']), mp.mpf('1e-8'))
            with patch.object(bulk.current.curvature, 'potential', return_value=[mp.mpf(0)]*4):
                missing = mp.diff(bulk.omega, mp.mpf('0.4'))-result['photon_bulk']+result['metric_bulk']
            self.assertGreater(abs(missing), mp.mpf('1e-8'))


if __name__ == '__main__':
    unittest.main()
