import json
import sys
import unittest
from pathlib import Path

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exchange as exchange


class ExchangeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.moments = exchange.exact_moments()
        cls.local = exchange.differentiated_controls()
        cls.points = exchange.point_controls()
        cls.direct = exchange.direct_controls()
        cls.sources = [exchange.source_pairing(*n) for n in exchange.SOURCE_ORDERS]

    def test_exact_recurrence(self):
        self.assertTrue(exchange.recurrence_identity())

    def test_primary_receipts(self):
        self.assertEqual(len(exchange.sources()['receipts']), 4)

    def test_endpoint_moment(self):
        self.assertEqual(self.moments['endpoint'], '1/12')

    def test_signed_profile_zero(self):
        self.assertEqual(self.moments['signed_profile_over_pi'], '0')

    def test_absolute_divergence_retained(self):
        self.assertGreater(self.moments['absolute_profile'], .01)
        self.assertTrue(self.moments['absolute_log_divergence'])

    def test_differentiated_bulk(self):
        self.assertTrue(all(r['bulk_relative_error'] < 1e-35 for r in self.local))

    def test_differentiated_boundary(self):
        self.assertTrue(all(r['boundary_relative_error'] < 1e-35 for r in self.local))

    def test_independent_cutoff_routes(self):
        self.assertTrue(all(c['route_relative_error'] < 1e-35 for r in self.points for c in r['checks']))

    def test_direct_coordinate_volume(self):
        self.assertTrue(all(r['checks'][-1]['bulk_relative_error'] < 1e-9 for r in self.direct))

    def test_direct_coordinate_boundary(self):
        self.assertTrue(all(r['checks'][-1]['boundary_relative_error'] < 1e-9 for r in self.direct))

    def test_point_limit(self):
        self.assertTrue(all(r['checks'][-1]['limit_relative_error'] < .02 for r in self.points))

    def test_point_cutoff_convergence(self):
        for row in self.points:
            self.assertTrue(all(a['limit_relative_error'] > b['limit_relative_error']
                                for a, b in zip(row['checks'], row['checks'][1:])))

    def test_fast_exact_evaluation(self):
        self.assertTrue(all(c['fast_relative_error'] < 1e-8 for r in self.points for c in r['checks']))

    def test_original_quadrature_failure_retained(self):
        self.assertTrue(all(r['checks'][-1]['original_gauss_relative_error'] > 1e-8 for r in self.points))

    def test_disjoint_preparation(self):
        self.assertTrue(all(r['support_gap'] > .48 for r in self.sources))

    def test_frozen_source_norm(self):
        r = json.loads((exchange.ROOT/'data/derived/holographic-bulk-source-v1/report.json').read_text())
        self.assertLess(abs(self.sources[-1]['boundary_norm']/float(r['compact']['norm_to_32'])-1), 1e-5)

    def test_source_grid_convergence(self):
        for a, b in zip(self.sources[-1]['cutoffs'], self.sources[-2]['cutoffs']):
            self.assertLess(abs(a['bilinear']/b['bilinear']-1), 1e-5)

    def test_source_cutoff_convergence(self):
        rows = self.sources[-1]['cutoffs']
        self.assertTrue(all(a['relative_error'] > b['relative_error'] for a, b in zip(rows, rows[1:])))

    def test_source_cutoff_limit(self):
        self.assertLess(self.sources[-1]['cutoffs'][-1]['relative_error'], .1)

    def test_scaling(self):
        value = exchange.boundary_array(.03, np.array([.7, 1., 1.4]))
        scaled = exchange.boundary_array(.06, np.array([1.4, 2., 2.8]))
        np.testing.assert_allclose(value, 64*scaled, rtol=1e-13)

    def test_radial_power_antiderivative(self):
        with mp.workdps(40):
            q, c = mp.mpf('.07'), mp.mpf('.2')
            for m, p in ((1, 5), (2, 7), (3, 9)):
                actual = mp.quad(lambda z: z**(2*m+1)/(z*z+c)**p, [mp.sqrt(q), 1, mp.inf])
                expected = exchange.radial_power_integral(m, p, q, c)
                self.assertLess(abs(actual/expected-1), mp.mpf('1e-30'))

    def test_invalid_positive_domain(self):
        for bad in (0, -1, np.inf, np.nan):
            with self.assertRaises(ValueError):
                exchange.boundary_array(bad, 1)
            with self.assertRaises(ValueError):
                exchange.boundary_pairing(.1, bad)

    def test_nonmonotone_signed_cutoff_not_hidden(self):
        row = self.points[1]
        self.assertGreater(row['checks'][0]['boundary'], row['limit'])
        self.assertLess(row['checks'][-1]['boundary'], row['limit'])


if __name__ == '__main__':
    unittest.main()
