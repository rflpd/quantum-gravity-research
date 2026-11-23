"""Coefficient arithmetic is not evidence of a controlled physical remainder."""
from fractions import Fraction
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_loop_hierarchy as run


class LoopHierarchyTest(unittest.TestCase):
    def test_normalizations_and_negative_control(self):
        values = run.coefficients()
        self.assertEqual(values['one_loop'], Fraction(1, 90))
        self.assertEqual(values['two_loop'], Fraction(4, 81))
        self.assertEqual(values['ratio_multiplier'], Fraction(40, 9))
        self.assertNotEqual(Fraction(64, 81)/values['one_loop'], values['ratio_multiplier'])
        with mp.workdps(60):
            self.assertLess(abs(mp.zeta(4)/mp.pi**4-mp.mpf(1)/90), mp.mpf('1e-55'))

    def test_scaling_and_invalid_input(self):
        with mp.workdps(60):
            base = run.scales('.3', '1000')
            for trial in (run.scales('.6', '1000'), run.scales('.3', '2000')):
                self.assertLess(abs(mp.mpf(trial['loop_over_nominal_gradient'])/mp.mpf(base['loop_over_nominal_gradient'])-4), mp.mpf('1e-55'))
            self.assertGreater(mp.mpf(base['loop_over_nominal_gradient']), 500)
        for e, mu in (('0', '1000'), ('.3', '-1'), ('nan', '1000'), ('.3', 'inf')):
            with self.assertRaises(ValueError):
                run.scales(e, mu)

    def test_saved_receipt(self):
        receipt = json.loads(run.OUTPUT.read_text())
        for name, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/name).read_bytes()).hexdigest(), digest)
        fixture = json.loads(run.INPUT.read_text())['fixture']
        self.assertEqual(run.scales(fixture['coupling'], fixture['mass_radius']), receipt['scales'])
        self.assertTrue(receipt['arithmetic_pass'])
        self.assertFalse(receipt['physical_control_established'])

    def test_source_version_erratum(self):
        correction = json.loads((run.OUTPUT.parent/'source-version-erratum.json').read_text())
        self.assertEqual(hashlib.sha256(run.OUTPUT.read_bytes()).hexdigest(), correction['original_receipt_sha256'])
        receipt = json.loads(run.OUTPUT.read_text())
        source = receipt['sources'][correction['affected_source_index']]
        self.assertEqual(source['version'], correction['recorded_version'])
        self.assertEqual(source['url'], correction['url'])
        self.assertEqual(correction['correct_version'], 'v1')


if __name__ == '__main__':
    unittest.main()
