import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import matyjasek_photon_sphere_controls as controls


class MatyjasekPhotonSphereTests(unittest.TestCase):
    def test_source_chain_and_exact_controls(self):
        config, evidence, rset = controls.load_inputs()
        self.assertTrue(evidence['all_markers_found'])
        self.assertTrue(rset['all_checks_pass'])
        self.assertEqual(config['source_pdf_sha256'],
                         '97aaa1dd8bbf5ad88264d579ddb3b9f78b48349561f7926e2baf7ee1e634395e')
        result = controls.geometric_controls()
        self.assertTrue(result['horizon']['beta_crosscheck'])
        self.assertEqual(result['eikonal']['delta_Omega_over_Omega0_coefficient'], '1/1102248')
        self.assertEqual(result['eikonal']['delta_lambda_over_lambda0_coefficient'], '-13/5511240')

    def test_coupling_radius_controls(self):
        config, _, _ = controls.load_inputs()
        result = controls.geometric_controls()
        rows = controls.coupling_controls(config, result)
        self.assertEqual([row['delta_radius_coefficient'] for row in rows],
                         ['-41/612360', '-13/612360', '127/612360'])
        self.assertEqual([row['delta_horizon_radius_coefficient'] for row in rows],
                         ['-113/241920', '-29/241920', '391/241920'])

    def test_saved_report_boundary(self):
        report_path = controls.ROOT / 'data/derived/matyjasek-photon-sphere-v1/report.json'
        report = json.loads(report_path.read_text())
        self.assertTrue(report['all_checks_pass'])
        self.assertIsNone(report['decision']['physical_gravitational_QNM_shift'])
        self.assertFalse(report['decision']['new_physics_claim'])


if __name__ == '__main__':
    unittest.main()
