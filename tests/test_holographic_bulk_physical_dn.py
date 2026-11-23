import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_physical_dn as subject


class PhysicalDNTests(unittest.TestCase):
    def test_uniform_matrix(self):
        data = subject.grid(9)
        expected, product, shape = subject.analytic(.04, data, True)
        np.testing.assert_allclose(expected, -np.diag(data[4]), atol=2e-14)
        np.testing.assert_allclose(product, expected, atol=2e-14)
        np.testing.assert_allclose(shape, 0., atol=2e-14)

    def test_zero_shape_baseline(self):
        data = subject.grid(9)
        value, residual = subject.graph_operator(0., .04, data)
        basis = data[-1]
        np.testing.assert_allclose(value, (basis*data[4])@basis.conj().T, atol=2e-14)
        self.assertLess(residual, 1e-13)

    def test_induced_metric(self):
        self.assertLess(subject.induced_metric_error(1e-5, .04, subject.grid(9)), 1e-8)


if __name__ == '__main__':
    unittest.main()
