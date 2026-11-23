import sys
from pathlib import Path
import numpy as np
from scipy.fft import fft2, ifft2

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_dealiased_quantum_ward import spatial_stress_derivative


def test_leg_derivatives_match_resolved_product_fourier_derivatives():
    # Coarse modes fit; their quadratic products do not. Triple resolution
    # resolves those products and allows exact restriction to coarse nodes.
    z = .17
    outputs = []
    for n in (15, 45):
        q = np.fft.fftfreq(n, 1/n)
        kx, ky = np.meshgrid(q, q, indexing='ij')
        x = np.arange(n)*2*np.pi/n
        xx, yy = np.meshgrid(x, x, indexing='ij')
        psi = np.cos(5*xx+4*yy)+.3*np.sin(6*yy)
        radial = .7*np.sin(5*xx+4*yy)+.2*np.cos(6*yy)
        h = fft2(psi)
        gradients = np.array([radial, ifft2(1j*kx*h).real, ifft2(1j*ky*h).real])
        tensor = z*gradients[:, None]*gradients[None, :]
        diagonal = (z*np.sum(gradients**2, axis=0)-.75*psi**2/z)/2
        for a in range(3):
            tensor[a, a] -= diagonal
        direct = np.stack([ifft2(1j*kx*fft2(tensor[1, a])+1j*ky*fft2(tensor[2, a])).real
                           for a in range(3)])
        leg = spatial_stress_derivative(z, h, fft2(radial), kx, ky)
        outputs.append((direct, leg))
    np.testing.assert_allclose(outputs[0][1], outputs[1][0][:, ::3, ::3], atol=2e-11)
    assert np.max(abs(outputs[0][0]-outputs[0][1])) > 1.
    np.testing.assert_allclose(outputs[1][0], outputs[1][1], atol=2e-11)
