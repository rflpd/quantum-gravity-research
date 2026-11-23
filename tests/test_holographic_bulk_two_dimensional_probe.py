import sys
from pathlib import Path
import numpy as np
from scipy.fft import fft2, ifft2, fftfreq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_two_dimensional_probe import heat_variation


def test_uniform_heat_exact():
    n, length = 31, 6.
    q = 2*np.pi*fftfreq(n, length/n)
    p2 = q[:,None]**2+q[None,:]**2
    phases = np.exp(-1j*(.4*q[:,None]+.7*q[None,:]))[None,:,:]
    a = .16**2/2
    measured = heat_variation(phases, np.ones((n,n)), p2, (length/n)**2, 16)
    expected = ifft2(2*a*p2*phases*np.exp(-a*p2)).real/(length/n)**2
    np.testing.assert_allclose(measured, expected, atol=1e-12)


def test_resolved_plane_wave_heat_mixing():
    n = 31
    z = np.arange(n)*2*np.pi/n
    q = fftfreq(n, 1/n)
    p2 = q[:,None]**2+q[None,:]**2
    field = np.cos(2*z[:,None]+z[None,:])
    sigma = np.cos(z[:,None]-2*z[None,:])
    # Orthogonal input/probe momenta: outgoing squared norm is 10, input 5.
    a = .16**2/2
    divided = (np.exp(-5*a)-np.exp(-10*a))/5
    expected = 15*divided*sigma*field
    measured = heat_variation(fft2(field)[None,:,:], sigma, p2, 1., 16)[0]
    np.testing.assert_allclose(measured, expected, atol=1e-12)
