import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import matyjasek_schwarzschild_rset_controls as rset


class MatyjasekRsetTests(unittest.TestCase):
    def test_source_evidence_and_hashes(self):
        config, evidence = rset.load_inputs()
        self.assertTrue(evidence['all_markers_found'])
        self.assertEqual(config['source_pdf_sha256'],
                         '97aaa1dd8bbf5ad88264d579ddb3b9f78b48349561f7926e2baf7ee1e634395e')

    def test_exact_local_identities(self):
        _, _, A, B, C = rset.sourced_components()
        import sympy as sp
        z = sp.symbols('z')
        f = 1 - 2 / z
        conservation = sp.factor(sp.diff(B, z) + sp.diff(f, z) / (2 * f) * (B - A)
                                 + 2 / z * (B - C))
        self.assertEqual(conservation, 0)
        self.assertEqual(sp.simplify((A - B).subs(z, 2)), 0)

    def test_saved_report_boundary(self):
        report_path = rset.ROOT / 'data/derived/matyjasek-rset-v1/report.json'
        report = json.loads(report_path.read_text())
        self.assertTrue(report['all_checks_pass'])
        self.assertIsNone(report['decision']['physical_gravitational_QNM_shift'])


if __name__ == '__main__':
    unittest.main()
