import unittest
from scripts.asymmetric_identifiability import components, diagnose, finite_match


class IdentifiabilityTests(unittest.TestCase):
    def test_rank_and_projection(self):
        self.assertTrue(diagnose()['passed'])

    def test_finite_matches_other_times(self):
        for a in (-.01, 0., .01):
            self.assertLess(finite_match(a, [.3, 7.1, 12.])['max_phase_error'], 1e-10)

    def test_invalid_geometry(self):
        with self.assertRaises(ValueError):
            components(-.02)
