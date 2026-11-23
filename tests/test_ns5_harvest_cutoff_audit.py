from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import ns5_harvest_cutoff_audit as control


class CutoffAuditTests(unittest.TestCase):
    def test_symbolic_factors(self):
        self.assertTrue(control.symbolic()['all_zero'])

    def test_positive_disjoint_spatial_integral(self):
        first, second = [control.spatial_integral(order) for order in (64, 96)]
        self.assertGreater(second['D'], 0.)
        self.assertLess(abs(first['D']/second['D']-1), 1e-10)
        self.assertGreater(second['slopes'][0]['slope'], 0.)
        self.assertLess(second['slopes'][-1]['slope'], 0.)

    def test_absolute_first_fourier_moment(self):
        expected = -2*control.spatial_integral(96)['D']
        result = control.fourier_moment(24, 512)
        self.assertLess(abs(result['absolute_first']/expected-1), 1e-7)
        self.assertLess(abs(result['zeroth']), 1e-8)
        self.assertLess(abs(result['second']), 1e-5)


if __name__ == '__main__':
    unittest.main()
