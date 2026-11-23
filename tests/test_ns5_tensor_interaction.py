from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_tensor_interaction as control
import audit_ns5_tensor_equations as audit


class NS5TensorTests(unittest.TestCase):
    def test_polarization_selection(self):
        result = control.selection_rule()
        self.assertTrue(result['proper_rotation'])
        self.assertTrue(result['generator_flip'])
        self.assertTrue(result['metric_flip'])
        self.assertEqual(result['odd_cubic_trace'], '0')
        self.assertEqual(result['even_quartic_trace'], '2')

    def test_ten_dimensional_reduction(self):
        result = control.reduction()
        self.assertTrue(result['all_zero'])
        self.assertEqual(result['residuals']['direct_ricci'], '0')
        self.assertEqual(result['residuals']['flux_norm'], '0')

    def test_omitted_breathing_stationarity(self):
        result = control.reduction()
        self.assertEqual(result['residuals']['sphere_stationarity'], '0')
        self.assertEqual(result['potential_at_radius'], '4/L**2')
        self.assertEqual(result['breathing_mass_squared'], '8/L**2')

    def test_black_hole_background(self):
        self.assertTrue(control.background_check()['all_zero'])

    def test_metric_dilaton_vertex_and_ward(self):
        result = control.vertex_and_ward()
        self.assertTrue(result['all_zero'])
        self.assertEqual(result['ward_residuals'], ['0', '0'])

    def test_omitted_dilaton_source_fails(self):
        result = control.vertex_and_ward()
        self.assertEqual(result['counterexample_eom'], '0')
        self.assertEqual(result['omitted_source_at_b1_r0'], '4')

    def test_retained_and_omitted_ten_dimensional_equations(self):
        result = audit.equation_check()
        self.assertEqual(result['metric_components_checked'], 55)
        self.assertTrue(result['all_zero'])
        self.assertEqual(result['flux_equation_residuals'], ['0', '0', '0'])


if __name__ == '__main__':
    unittest.main()
