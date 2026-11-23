from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_external_table_control as control


class QuarticExternalTests(unittest.TestCase):
    def test_lfs_identity_and_table(self):
        value,receipt=control.load_table()
        self.assertEqual(receipt['bytes'],967)
        self.assertEqual(value,complex(-.079381,-.057608))

    def test_pointer_is_not_payload(self):
        expected,size=control.expected_payload()
        with self.assertRaises(ValueError):
            control.verify_payload(control.POINTER.read_bytes(),expected,size)

    def test_wrong_sign_rejected_by_comparison(self):
        result=control.calculate()
        self.assertTrue(result['all_checks_pass'])
        self.assertFalse(result['older_printed_fractional_comparison_resolved'])
        self.assertGreater(abs(complex(*result['rows'][0]['canonical_derivative'])+complex(*result['zero_spin_table_value'])),.1)


if __name__=='__main__':
    unittest.main()
