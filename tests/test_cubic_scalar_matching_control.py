from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import cubic_scalar_matching_control as matching


class CubicScalarMatchingTests(unittest.TestCase):
    def test_pinned_scalar_normalization(self):
        result=matching.normalization()
        self.assertTrue(result['passed'])
        self.assertEqual(result['alpha_per_epsilon_d9'],'32')
        self.assertEqual(result['lambda_times_pi_m2_over_G'],'1/30240')

    def test_zero_spin_table_and_receipt(self):
        value,receipt=matching.published_row()
        self.assertEqual(receipt['sha256'],matching.TABLE_HASH)
        self.assertAlmostEqual(value.real,.2460610731330508,places=15)
        self.assertAlmostEqual(value.imag,-.13213393827730824,places=15)

    def test_changed_table_rejected(self):
        with patch.object(matching,'digest',return_value='wrong'):
            with self.assertRaisesRegex(ValueError,'Pinned independent response table changed'):
                matching.published_row()


if __name__=='__main__':
    unittest.main()
