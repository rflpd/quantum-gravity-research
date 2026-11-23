import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_primary_contact as contact


class PrimaryContactTests(unittest.TestCase):
    def test_half_turn_obstruction(self):
        self.assertEqual(contact.polynomial_space(3,half_turn=True)['nullity'],0)
        self.assertEqual(contact.polynomial_space(2,half_turn=True)['nullity'],9)

    def test_rotation_and_Ward_constraints(self):
        self.assertEqual(contact.polynomial_space(2,conserved=True)['nullity'],1)
        self.assertEqual(contact.polynomial_space(2,conserved=True,traceless=True)['nullity'],0)

    def test_counterterm_affects_actual_source(self):
        self.assertGreater(abs(contact.source_trace(64,128)),1e-6)


if __name__=='__main__': unittest.main()
