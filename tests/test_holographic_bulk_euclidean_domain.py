import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_euclidean_domain as domain


class EuclideanDomainTests(unittest.TestCase):
    def test_curvature(self):
        self.assertTrue(domain.curvature_check()['exact'])

    def test_modes(self):
        self.assertTrue(all(domain.mode_geometry()['identities'].values()))

    def test_finite_boundary_required(self):
        rows = domain.mode_geometry()['slabs']
        self.assertTrue(all(r['exact'] for r in rows))
        self.assertTrue(any(r['boundary'] != '0' for r in rows))

    def test_source_recurrence(self):
        result = domain.source_expansion()
        self.assertTrue(result['recurrence'])
        self.assertTrue(result['leading_matches'])
        self.assertTrue(result['leading_trace'])

    def test_fourier(self):
        self.assertLess(max(r['scaled_remainder'] for r in domain.fourier_rows()),.01)


if __name__ == '__main__':
    unittest.main()
