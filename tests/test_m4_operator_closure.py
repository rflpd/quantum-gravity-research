import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import audit_m4_operator_closure as audit


class M4OperatorClosureTests(unittest.TestCase):
    def test_sources_and_local_inputs(self):
        _, sources, local_inputs = audit.load_inputs()
        self.assertEqual(len(sources), 6)
        self.assertTrue(all(row['found'] for source in sources for row in source['markers']))
        self.assertTrue(all(row['passed'] for item in local_inputs for row in item['checks']))

    def test_missing_operator_map_is_explicit(self):
        config, sources, local_inputs = audit.load_inputs()
        result = audit.build_result(config, sources, local_inputs)
        self.assertTrue(result['a3_independent_crosscheck']['passed'])
        self.assertEqual(result['a3_independent_crosscheck']['normalized_real_scalar_cubic_coefficient'], '1/483840')
        self.assertEqual(result['closure']['ricci_flat_scalar_a4_compact_term_count'], 9)
        self.assertTrue(result['decision']['continue_current_model'])
        self.assertTrue(result['closure']['string_inspired_scalar_gauge_minimal_basis_available'])
        self.assertTrue(result['closure']['string_based_on_shell_graviton_amplitude_route_available'])
        self.assertFalse(result['closure']['string_sources_directly_close_heavy_scalar_curved_a4'])
        self.assertTrue(result['closure']['canonical_scalar_loop_R4_coefficients_available'])
        self.assertTrue(result['closure']['leading_plane_wave_R4_phase_match_saved_report_verified'])
        self.assertFalse(result['closure']['upstream_arithmetic_rerun_by_this_audit'])
        self.assertFalse(result['closure']['heat_kernel_a4_to_canonical_R4_match_available'])
        self.assertFalse(result['decision']['string_inspired_amplitude_matching_is_a_complete_off_shell_map'])
        self.assertFalse(result['decision']['using_on_shell_R4_coefficients_as_the_full_a4_functional_is_valid'])
        self.assertFalse(result['closure']['canonical_quartic_weyl_operator_map_available'])
        self.assertFalse(result['closure']['linearized_axial_metric_hessian_available'])
        self.assertIsNone(result['closure']['physical_m4_gravitational_QNM_shift'])

    def test_saved_boundary(self):
        report = json.loads((audit.ROOT / 'data/derived/m4-operator-closure-v1/report.json').read_text())
        self.assertTrue(report['all_checks_pass'])
        self.assertFalse(report['decision']['new_physics_claim'])
        self.assertFalse(report['decision']['static_m4_control_is_sufficient_for_QNM'])

    def test_changed_unchecked_field_is_rejected(self):
        config = json.loads(audit.CONFIG.read_text())
        item = config['local_gate_inputs'][-1]
        payload = json.loads((audit.ROOT / item['path']).read_text())
        payload['settings'] = []
        with patch.object(Path, 'read_bytes', return_value=json.dumps(payload).encode()):
            with self.assertRaisesRegex(ValueError, 'Local input hash changed'):
                audit.read_local_input(item)


if __name__ == '__main__':
    unittest.main()
