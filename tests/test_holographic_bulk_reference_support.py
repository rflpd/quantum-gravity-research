import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_reference_support as subject


class ReferenceSupportTests(unittest.TestCase):
    def test_positive_disjoint(self):
        self.assertGreater(np.min(np.linalg.eigvalsh(subject.K-.2*subject.V)),0.)
        np.testing.assert_array_equal(subject.A@subject.V,0.)

    def test_canonical_force(self):
        result = subject.source_controls()
        self.assertGreater(result['target'],1e-6)
        self.assertAlmostEqual(result['target'],result['force_from_covariance'],places=14)
        self.assertAlmostEqual(result['target']+result['reference_derivative']/np.sqrt(2),0.,places=14)

    def test_state_normalization(self):
        result = subject.projector_control()
        self.assertLess(max(result['projector_errors']),1e-13)
        self.assertLess(result['tangent_error'],1e-8)

    def test_joint_weights(self):
        result = subject.joint_control()
        self.assertGreater(abs(result['target']),1e-6)
        self.assertTrue(all(r['relative_error']<1e-5 for r in result['rows']))


if __name__ == '__main__':
    unittest.main()
