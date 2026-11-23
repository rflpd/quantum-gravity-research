import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import matyjasek_photon_sphere_m4_controls as controls


class MatyjasekPhotonSphereM4Tests(unittest.TestCase):
    def test_source_chain_and_exact_controls(self):
        config, evidence, rset, m2 = controls.load_inputs()
        self.assertTrue(evidence['all_markers_found'])
        self.assertTrue(rset['all_checks_pass'])
        self.assertTrue(m2['all_checks_pass'])
        result = controls.geometric_controls()
        self.assertTrue(result['horizon']['beta_crosscheck'])
        self.assertEqual(result['eikonal']['delta_Omega_over_Omega0_coefficient'],
                         '313/372008700')
        self.assertEqual(result['eikonal']['delta_lambda_over_lambda0_coefficient'],
                         '-2459/372008700')
        self.assertEqual(config['source_pdf_sha256'],
                         '97aaa1dd8bbf5ad88264d579ddb3b9f78b48349561f7926e2baf7ee1e634395e')

    def test_coupling_radius_controls(self):
        config, _, _, _ = controls.load_inputs()
        result = controls.geometric_controls()
        rows = controls.coupling_controls(config, result)
        self.assertEqual([row['delta_radius_coefficient'] for row in rows],
                         ['-53/3542940', '-71/7085880', '13/885735'])
        self.assertEqual([row['delta_horizon_radius_coefficient'] for row in rows],
                         ['31/345600', '17/2419200', '-983/2419200'])

    def test_order_comparison(self):
        config, _, _, m2 = controls.load_inputs()
        result = controls.order_comparison(config, controls.geometric_controls(), m2)
        self.assertTrue(result['asymptotic_order_check'])
        self.assertEqual(result['m4_over_m2_raw_frequency_coefficient'], '626/675')
        self.assertEqual(result['m4_over_m2_raw_lyapunov_coefficient'], '4918/1755')
        self.assertEqual(result['heavy_ratio_rows'][0]['mM'], '10')

    def test_saved_report_boundary(self):
        report_path = controls.ROOT / 'data/derived/matyjasek-photon-sphere-m4-v1/report.json'
        report = json.loads(report_path.read_text())
        self.assertTrue(report['all_checks_pass'])
        self.assertIsNone(report['decision']['physical_gravitational_QNM_shift'])
        self.assertFalse(report['decision']['new_physics_claim'])


if __name__ == '__main__':
    unittest.main()
