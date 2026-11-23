from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_local_order_comparison as comparison


class ScalarOrderTests(unittest.TestCase):
    def test_exact_matching_and_ratio(self):
        data=comparison.load_inputs()
        c,q=comparison.coefficients(data)
        self.assertEqual(q[0]/q[1],11)
        self.assertEqual(c/q[1],20)

    def test_mass_scalings(self):
        values=(.246-.132j,-.079-.058j,-.199-.352j)
        a,b=comparison.contributions(*values,10)
        c,d=comparison.contributions(*values,20)
        self.assertAlmostEqual(abs(a/c-4),0,places=12)
        self.assertAlmostEqual(abs(b/d-16),0,places=12)

    def test_invalid_domain_rejected(self):
        for u in (0,9.99,float('nan'),float('inf')):
            with self.assertRaises(ValueError):
                comparison.contributions(1,1,1,u)

    def test_hash_change_rejected(self):
        with patch.object(comparison,'digest',return_value='wrong'):
            with self.assertRaisesRegex(ValueError,'Frozen input changed'):
                comparison.load_inputs()

    def test_combination_remains_scoped(self):
        result=comparison.calculate()
        self.assertTrue(result['all_checks_pass'])
        self.assertEqual(result['rows'][0]['combinations'],96)
        self.assertIsNone(result['full_finite_mass_prediction'])
        self.assertFalse(result['observability_assessed'])


if __name__=='__main__':
    unittest.main()
