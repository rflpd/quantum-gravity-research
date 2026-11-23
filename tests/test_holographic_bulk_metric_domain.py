import sys
from pathlib import Path
import unittest

import mpmath as mp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_metric_domain as domain


class MetricDomainTests(unittest.TestCase):
    def test_exact_series_and_tail_degrees(self):
        algebra,_=domain.exact_algebra()
        for row in algebra['families']:
            self.assertTrue(all(v=='0' for v in row['series_residuals']))
            self.assertGreaterEqual(row['tail_power'],row['power'])
        for row in algebra['families'][:2]:
            self.assertGreaterEqual(row['tail_power'],row['power']+1)

    def test_all_lower_moments(self):
        with mp.workdps(45):
            rows=domain.all_lower_moments()
        self.assertEqual(len({r['name'] for r in rows}),10)
        self.assertLess(max(r['absolute_error'] for r in rows),1e-30)

    def test_source_taylor_majorants(self):
        self.assertEqual(domain.exact_algebra()[0]['source_majorants'],['4/3','2','2/3'])


if __name__=='__main__':
    unittest.main()
