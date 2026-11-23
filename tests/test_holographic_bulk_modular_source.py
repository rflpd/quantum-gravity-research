import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_modular_source as modular


class ModularSourceTests(unittest.TestCase):
    def test_kernel_closed_form(self):
        for u in (-12.,-1.,0.,1.,12.):
            tau = 1.2
            expected = 1/(4*np.sinh((u+1j*tau)/2)**2)
            np.testing.assert_allclose(modular.kernel(u,tau),expected,rtol=1e-13)

    def test_source_reflection_and_support(self):
        tau = np.linspace(.1,2*np.pi-.1,101)
        np.testing.assert_allclose(modular.source(tau,.3),modular.source(2*np.pi-tau,.3),atol=1e-14)
        np.testing.assert_array_equal(modular.source(tau,2.),0)

    def test_zero_frequency_sign(self):
        np.testing.assert_allclose(modular.fourier(0.,np.array([.5,2.,5.])),[-1,-1,-1])

    def test_reject_kernel_pole(self):
        with self.assertRaises(ValueError):
            modular.kernel(0.,0.)


if __name__ == '__main__':
    unittest.main()
