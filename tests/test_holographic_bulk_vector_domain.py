import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_vector_domain as vector


class VectorDomainTests(unittest.TestCase):
    def test_covector_modes_and_divergences(self):
        result=vector.algebra()
        self.assertEqual(result['mode_residuals'],[['0']*3]*3)
        self.assertEqual(result['divergence_residuals'],['0']*3)
        self.assertEqual(result['field_strength_residuals'],['0']*4)

    def test_gram_without_premature_diagonal_limit(self):
        result=vector.algebra()
        self.assertEqual(result['gram_integrand_residuals'],['0']*3)
        self.assertEqual(result['radial_commutator'],'0')
        self.assertEqual(result['mixed_gram'],'0')

    def test_equal_time_contact(self):
        self.assertEqual(vector.algebra()['equal_time_tz_contact'],'0')


if __name__=='__main__':
    unittest.main()
