import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import audit_qnm_perturbation_methods as audit


class QnmPerturbationMethodTests(unittest.TestCase):
    def test_pinned_sources_and_local_gates(self):
        _, sources, local_inputs = audit.load_inputs()
        self.assertEqual(len(sources), 2)
        self.assertTrue(all(row['found'] for source in sources for row in source['markers']))
        self.assertTrue(all(row['passed'] for item in local_inputs for row in item['checks']))

    def test_method_boundary(self):
        config, sources, local_inputs = audit.load_inputs()
        result = audit.build_result(config, sources, local_inputs)
        self.assertTrue(result['method_transfer']['perturbative_master_equation_framework_available'])
        self.assertTrue(result['method_transfer']['analytic_contour_regularization_for_divergent_QNM_bilinear_available'])
        self.assertFalse(result['decision']['gravitational_master_equation_for_current_metric_available'])
        self.assertFalse(result['decision']['retarded_finite_mass_stress_kernel_available'])
        self.assertIsNone(result['decision']['physical_gravitational_QNM_shift'])

    def test_saved_boundary(self):
        report = json.loads((audit.ROOT / 'data/derived/qnm-method-gate-v1/report.json').read_text())
        self.assertTrue(report['all_checks_pass'])
        self.assertFalse(report['decision']['new_physics_claim'])
        self.assertIsNone(report['decision']['physical_gravitational_QNM_shift'])


if __name__ == '__main__':
    unittest.main()
