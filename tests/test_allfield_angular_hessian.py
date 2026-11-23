"""Complete angular Hessian, reconstruction, and directional corruption check."""
import copy
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_angular_hessian as angular


class AngularHessianTest(unittest.TestCase):
    def test_complete_receipt_and_checkpoint(self):
        payload = json.loads(angular.OUTPUT.read_text())
        self.assertEqual([row['spec'] for row in payload['rows']], angular.tasks())
        self.assertEqual(len(payload['rows']), 1122)
        checkpoint = [json.loads(line) for line in angular.CHECKPOINT.read_text().splitlines()]
        self.assertEqual(sorted(checkpoint, key=lambda row: row['spec']['id']), payload['rows'])
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((angular.ROOT/name).read_bytes()).hexdigest(), digest, name)
        previous = json.loads(angular.angular.OUTPUT.read_text())
        self.assertEqual(angular.summarize(payload['rows'], previous), payload['checks'])
        self.assertTrue(payload['checks']['pass'])
        self.assertEqual(payload['workers'], 32)
        self.assertLess(angular.OUTPUT.stat().st_size+angular.CHECKPOINT.stat().st_size, 4*1024**2)

    def test_all_matrix_values_reconstructed_from_nodes(self):
        payload = json.loads(angular.OUTPUT.read_text())
        with mp.workdps(60):
            _, matrix = angular.matrices(payload['rows'])
            encoded = [[[mp.nstr(matrix[i, j].real, 55), mp.nstr(matrix[i, j].imag, 55)]
                        for j in range(33)] for i in range(33)]
        self.assertEqual(encoded, payload['matrix'])

    def test_corrupt_node_detected(self):
        payload = json.loads(angular.OUTPUT.read_text())
        rows = copy.deepcopy(payload['rows'])
        with mp.workdps(60):
            rows[0]['value'][0] = str(mp.mpf(rows[0]['value'][0])+mp.mpf('1e-4'))
        previous = json.loads(angular.angular.OUTPUT.read_text())
        result = angular.summarize(rows, previous)
        self.assertFalse(result['pass'])
        self.assertTrue(any(mp.mpf(row['integrated_error']) > mp.mpf('1e-25') for row in result['probes']))


if __name__ == '__main__':
    unittest.main()
