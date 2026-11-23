import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import audit_semiclassical_qnm_prior as audit


class SemiclassicalQnmPriorTests(unittest.TestCase):
    def test_source_receipt_and_markers(self):
        config, receipt, _, markers = audit.load_inputs()
        self.assertEqual(receipt['sha256'], config['source_pdf_sha256'])
        self.assertTrue(all(row['found'] for row in markers))

    def test_coordinate_term_is_nonzero(self):
        config, _, _, _ = audit.load_inputs()
        result = audit.coordinate_audit(config)
        self.assertTrue(result['nonzero_at_all_settings'])
        self.assertGreater(float(result['rows'][1]['abs_coordinate_term_over_abs_Vsc']), 0.2)
        self.assertAlmostEqual(
            float(result['rows'][1]['abs_coordinate_term_over_abs_Vsc']),
            0.2134075122999035, places=12)
        self.assertAlmostEqual(
            float(result['rows'][-1]['abs_coordinate_term_over_abs_Vsc']),
            14.5495081320339, places=12)

    def test_saved_boundary(self):
        report = json.loads((audit.ROOT / 'data/derived/semiclassical-qnm-prior-v1/report.json').read_text())
        self.assertTrue(report['all_checks_pass'])
        self.assertFalse(report['qnm_bilinear_audit']['closed'])
        self.assertIsNone(report['decision']['physical_gravitational_QNM_shift'])
        self.assertFalse(report['decision']['new_physics_claim'])


if __name__ == '__main__':
    unittest.main()
