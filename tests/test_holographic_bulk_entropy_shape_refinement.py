import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_entropy_shape_refinement as refinement


class ShapeRefinementTests(unittest.TestCase):
    def test_canonical_composite_derivative(self):
        row = refinement.improvement_case(.7)
        self.assertLess(row['phi_square_relative_error'], 1e-7)
        self.assertLess(row['shell_relative_change'], 1e-7)
        self.assertLess(row['source_relative_change'], 1e-7)

    def test_improved_stress_requires_boundary_contact(self):
        row = refinement.improvement_case(.7)
        self.assertAlmostEqual(row['improved_fraction'], 1/3, places=7)
        self.assertAlmostEqual(row['contact_fraction'], 2/3, places=7)
        self.assertLess(row['restored_relative_error'], 1e-12)
        self.assertGreater(row['omitted_contact_relative_error'], .6)


if __name__ == '__main__':
    unittest.main()
