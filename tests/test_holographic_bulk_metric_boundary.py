import sys
from pathlib import Path
import unittest

import mpmath as mp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_metric_boundary as boundary


class MetricBoundaryTests(unittest.TestCase):
    def test_exact_asymptotic_orders(self):
        result=boundary.asymptotic()
        self.assertEqual(result['boundary_hessian_identity'],'0')
        self.assertEqual(result['families'][0]['leading_coefficient'],'-1/pi')
        self.assertEqual(result['families'][1]['leading_coefficient'],'3/pi')
        self.assertEqual([r['total_order'] for r in result['families'][:2]],[1,1])
        self.assertTrue(all(r['total_order']>=2 for r in result['families'][2:]))

    def test_reflected_banks(self):
        with mp.workdps(40):
            self.assertLess(max(r['relative_error'] for r in boundary.bank_controls()),1e-7)

    def test_causal_moments_with_tail(self):
        with mp.workdps(45):
            rows=boundary.moments(mp.mpf(3))
        self.assertLess(max(r['absolute_error'] for r in rows),1e-30)
        self.assertGreater(abs(rows[2]['tail']),.1)


if __name__=='__main__':
    unittest.main()
