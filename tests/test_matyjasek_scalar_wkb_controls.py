import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import matyjasek_scalar_wkb_controls as controls


class MatyjasekScalarWkbTests(unittest.TestCase):
    def test_source_chain_and_finite_rows(self):
        config, evidence, rset, m2, m4 = controls.load_inputs()
        self.assertTrue(evidence['all_markers_found'])
        self.assertTrue(rset['all_checks_pass'])
        self.assertTrue(m2['all_checks_pass'])
        self.assertTrue(m4['all_checks_pass'])
        corrections = controls.source_corrections()
        row = controls.wkb_row(10, 0, '1/6', 'm2', corrections, 40)
        self.assertEqual(row['branch'], 'm2')
        self.assertTrue(float(row['relative_omega_coefficient_real']) != 0.0)
        self.assertTrue(float(row['relative_omega_coefficient_imag']) != 0.0)
        self.assertEqual(config['source_pdf_sha256'],
                         '97aaa1dd8bbf5ad88264d579ddb3b9f78b48349561f7926e2baf7ee1e634395e')

    def test_eikonal_limit_direction(self):
        config, _, _, m2, m4 = controls.load_inputs()
        corrections = controls.source_corrections()
        for branch, report in (('m2', m2), ('m4', m4)):
            row = controls.wkb_row(100, 0, '1/6', branch, corrections, 45)
            geometric = controls.geometric_relative(branch, 100, 0, m2, m4)
            difference = controls.complex_from_row(row) - geometric
            self.assertLess(abs(difference), 1e-7)

    def test_saved_report_boundary(self):
        report = json.loads((controls.ROOT / 'data/derived/matyjasek-scalar-wkb-v1/report.json').read_text())
        self.assertTrue(report['all_checks_pass'])
        self.assertIsNone(report['decision']['physical_gravitational_QNM_shift'])
        self.assertTrue(report['decision']['scalar_test_field_proxy'])
        self.assertFalse(report['decision']['new_physics_claim'])


if __name__ == '__main__':
    unittest.main()
