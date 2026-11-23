import sys
from pathlib import Path
import numpy as np
from scipy.fft import fft2, ifft2
from numpy.polynomial.legendre import leggauss

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_preparation_tail import tail_moments, tensor_products
from holographic_bulk_regulated_quantum_ward import cross_kernel, NORMAL
from holographic_bulk_collar_smear_transport import CollarWeight


def test_moments_equal_direct_operator_tail_integral():
    n, z, order = 25, .13, 16
    q = np.fft.fftfreq(n, 1/n)
    kx, ky = np.meshgrid(q, q, indexing='ij')
    x = 2*np.pi*np.arange(n)/n
    xx, yy = np.meshgrid(x, x, indexing='ij')
    f = np.cos(2*xx+yy)+.4*np.sin(3*yy)
    fh = fft2(f)
    p = np.hypot(kx, ky)
    weight = CollarWeight(.04, .4, 36)
    moments = tail_moments(z, p, weight, order)
    actual = tensor_products(z, fh, *moments, kx, ky)
    expected = np.zeros_like(actual)
    nodes, weights = leggauss(order)
    for lo, hi in ((z, .2), (.2, .4)):
        for r, dr in zip(lo+(nodes+1)*(hi-lo)/2, weights*(hi-lo)/2):
            P, Pz = cross_kernel(r, p, weight)
            Ar = 2*NORMAL*weight.base(r)[1]*f*ifft2(fh*(Pz+P/(2*r))).real
            Ai = np.array([2*NORMAL*weight.base(r)[1]*f*ifft2(1j*k*fh*P).real for k in (kx, ky)])
            divAi = ifft2(1j*kx*fft2(Ai[0])+1j*ky*fft2(Ai[1])).real
            expected[0] -= np.sqrt(2)*dr*(r*Ar/2+(r*r-z*z)*divAi/4)
            expected[1:] -= np.sqrt(2)*dr*Ai/2
    np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=2e-10)
    for moment in tail_moments(.4, p, weight):
        assert not np.any(moment)


def test_trace_requires_inhomogeneous_scalar_term():
    # Analytic arbitrary scalar, not restricted to the homogeneous KG equation.
    z, exponent, mass = .19, 1.8, -.75
    phi = z**exponent
    gradient_squared = exponent**2*phi**2
    canonical_trace = -.5*gradient_squared-1.5*mass*phi**2
    box_square = 2*exponent*(2*exponent-2)*phi**2
    source = (exponent*(exponent-2)-mass)*phi
    old = -(box_square-3*phi**2)/4
    np.testing.assert_allclose(canonical_trace, old+.5*phi*source, atol=1e-15)
    assert abs(canonical_trace-old) > 1e-5
