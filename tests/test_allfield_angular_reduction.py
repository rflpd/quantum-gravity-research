"""Angular quadrature moments, complete receipts, and held-out failure control."""
import copy
from fractions import Fraction
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_angular_reduction as angular


class AngularReductionTest(unittest.TestCase):
    def test_three_point_exact_moments_and_degree_limit(self):
        for degree in range(6):
            if degree == 0:
                quadrature = Fraction(8, 9)+2*Fraction(5, 9)
            elif degree % 2:
                quadrature = Fraction(0)
            else:
                quadrature = 2*Fraction(5, 9)*Fraction(3, 5)**(degree//2)
            exact = Fraction(0) if degree % 2 else Fraction(2, degree+1)
            self.assertEqual(quadrature, exact)
        self.assertNotEqual(2*Fraction(5, 9)*Fraction(3, 5)**3, Fraction(2, 7))

    def test_complete_design_and_receipt(self):
        payload = json.loads(angular.OUTPUT.read_text())
        self.assertEqual(payload['design'], angular.design())
        self.assertEqual(len(payload['design']['points']), 14)
        self.assertEqual([row['spec'] for row in payload['rows']], angular.tasks())
        self.assertEqual(len(payload['rows']), 42)
        checkpoint = [json.loads(line) for line in angular.CHECKPOINT.read_text().splitlines()]
        self.assertEqual(sorted(checkpoint, key=lambda row: row['spec']['id']), payload['rows'])
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((angular.ROOT/name).read_bytes()).hexdigest(), digest, name)
        previous = json.loads(angular.coupled.OUTPUT.read_text())
        self.assertEqual(angular.summarize(payload['rows'], previous), payload['checks'])
        self.assertTrue(payload['checks']['pass'])
        self.assertEqual(payload['workers'], 32)
        self.assertLess(angular.OUTPUT.stat().st_size+angular.CHECKPOINT.stat().st_size, 2*1024**2)

    def test_held_out_corruption_is_detected_without_refitting(self):
        payload = json.loads(angular.OUTPUT.read_text())
        rows = copy.deepcopy(payload['rows'])
        row = next(r for r in rows if r['spec']['k'] == 0 and r['spec']['node'] == 'hold0')
        with mp.workdps(60):
            row['value'][0] = str(mp.mpf(row['value'][0])+mp.mpf('.00001'))
        previous = json.loads(angular.coupled.OUTPUT.read_text())
        result = angular.summarize(rows, previous)
        self.assertFalse(result['pass'])
        self.assertGreater(mp.mpf(result['cases'][0]['held_out_error']), mp.mpf('.01'))
        self.assertEqual(result['cases'][0]['coefficients'], payload['checks']['cases'][0]['coefficients'])


if __name__ == '__main__':
    unittest.main()
