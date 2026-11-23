import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_local_quantum_ward import LocalContraction


def test_covariant_divergence_against_offshell_scalar_identity():
    n = 65
    x = 2*np.pi*np.arange(n)/n
    xx, yy = np.meshgrid(x, x, indexing='ij')
    q = np.fft.fftfreq(n, 1/n)
    calc = LocalContraction.__new__(LocalContraction)
    calc.kx, calc.ky = np.meshgrid(q, q, indexing='ij')
    power, mass = 1.7, -.75

    def fields(z):
        phi = z**power*np.cos(xx)*np.cos(2*yy)
        derivatives = np.array([power*phi/z, -z**power*np.sin(xx)*np.cos(2*yy),
                                -2*z**power*np.cos(xx)*np.sin(2*yy)])
        tensor = derivatives[:, None]*derivatives[None, :]
        diagonal = (np.sum(derivatives**2, axis=0)+mass*phi**2/z**2)/2
        for a in range(3):
            tensor[a, a] -= diagonal
        return phi, derivatives, tensor

    z, step = .23, 1e-6
    phi, derivatives, center = fields(z)
    measured = calc.divergence(z, center, fields(z+step)[2], fields(z-step)[2], step)
    equation = (power*(power-2)-5*z*z-mass)*phi
    expected = z*z*equation*derivatives
    np.testing.assert_allclose(measured, expected, rtol=1e-7, atol=1e-11)
