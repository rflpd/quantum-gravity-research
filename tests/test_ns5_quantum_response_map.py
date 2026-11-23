from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_quantum_response_map as control
import audit_ns5_preparation_generator as audit


class QuantumMapTests(unittest.TestCase):
    def test_symbolic_shift_and_triples(self):
        self.assertTrue(control.symbolic()['all_zero'])

    def test_receiver_support(self):
        np.testing.assert_allclose(control.receiver_bump(np.array([0., .4, .44, .48, .5])), [0, 0, 1, 0, 0], atol=1e-13)

    def test_receiver_constant(self):
        self.assertLess(abs(control.receiver(np.ones((257, 257)))-1), 1e-5)

    def test_complement_orthogonality(self):
        for i in (0, 1):
            self.assertLess(abs(control.pairing(control.basis_function(i), control.complement)), 1e-10)

    def test_reduced_generator(self):
        self.assertTrue(audit.generator_identity()['all_zero'])

    def test_alternate_complement_quadrature(self):
        self.assertLess(max(map(abs, audit.gauss_pairings(128))), 1e-10)

    def test_linear_fields_match_prior(self):
        full = control.linear_fields(48)
        previous = control.cubic.canonical.propagate_modes(48, np.array(control.cubic.canonical.normalization()['transform']))
        np.testing.assert_allclose(full[..., :4], previous, atol=1e-13)

    def test_matrix_sign_and_fifth_order_counterexample(self):
        tensor = np.linspace(-.4, .3, 20)
        result = control.matrix_controls((12, .01, [.1, -.2, .3, .1], tensor))
        self.assertLess(result['max_cubic_block_error'], 1e-9)
        self.assertLess(result['quintic_block_error'], 1e-9)
        self.assertLess(result['displaced_vacuum_mean_error'], 1e-9)
        self.assertGreater(result['ccr_full_matrix_defect'], .1)
        self.assertAlmostEqual(result['states'][1]['quintic_change'], 3*result['states'][0]['quintic_change'], places=12)


if __name__ == '__main__':
    unittest.main()
