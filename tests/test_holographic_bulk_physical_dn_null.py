"""Post-review check of the transported null vector, not mode deletion."""

import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_physical_dn as subject


class PhysicalDNNullTests(unittest.TestCase):
    def test_finite_graph_null(self):
        data, wall, amplitude = subject.grid(9), .04, .02
        omega, ox, oy = subject.geometry(*data[:2])
        jacobian = np.sqrt(1+amplitude**2*wall**2*(ox*ox+oy*oy))
        vector = np.sqrt(jacobian)/np.sqrt(1-amplitude*omega)
        operator, _ = subject.graph_operator(amplitude, wall, data)
        self.assertLess(np.linalg.norm(operator@vector)/np.linalg.norm(vector), 1e-13)

    def test_null_vector_derivative(self):
        data = subject.grid(9)
        basis, radius = data[-1], data[4]
        omega = subject.geometry(*data[:2])[0]
        variation = subject.analytic(.04, data)[0]
        constant = basis.conj().T@np.ones_like(omega)
        correction = basis.conj().T@(omega/2)
        np.testing.assert_allclose(variation@constant+radius*correction, 0., atol=1e-13)


if __name__ == '__main__':
    unittest.main()
