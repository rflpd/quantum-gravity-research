import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_boundary_source_tensor as source


class BoundarySourceTensorTests(unittest.TestCase):
    def test_finite_metric_variation(self):
        result = source.audit(13)
        self.assertLess(result['relative_error'], 1e-6)
        self.assertGreater(result['omitted_endpoint_relative'], .01)
        self.assertLess(result['weak_strong_on_profile'], 1e-10)

    def test_periodic_derivatives(self):
        Dx, Dy = source.spectral(13)
        np.testing.assert_allclose(Dx.T, -Dx, atol=1e-14)
        np.testing.assert_allclose(Dy.T, -Dy, atol=1e-14)
        np.testing.assert_allclose(Dx@np.ones(169), 0., atol=1e-14)
