import sys
from pathlib import Path
import numpy as np
from scipy.fft import fft2, ifft2, fftfreq

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_source_functional_derivatives import calculate, source_derivative, mask_gradient
from holographic_bulk_heat_preparation import cap_filter, GAP
from holographic_bulk_metric import source_grid


def test_mask_gradient():
    y = np.linspace(-GAP+.001, -GAP/2-.001, 41)
    step = 1e-7
    measured = (cap_filter(y+step)-cap_filter(y-step))/(2*step)
    np.testing.assert_allclose(mask_gradient(y), measured, atol=1e-7)


def test_source_derivative_against_direct_point_contraction():
    n, L = 35, 10.
    d = L/n
    z = np.arange(n)*d-L/2
    q = 2*np.pi*fftfreq(n,d)
    p = np.hypot(q[:,None],q[None,:])
    C = -np.pi*p*(2+.005*p)/(1+.005*p)**2
    centers = z[[12,15]]
    predicted = source_derivative(centers,n,L)
    for b,value in zip(centers,predicted):
        phase = np.exp(-1j*((z[10]+L/2)*q[:,None]+(b+L/2)*q[None,:]))
        f = cap_filter(z)[None,:]*ifft2(phase*np.exp(-.16**2*p*p/2)).real/d**2
        direct = -np.sum(f*ifft2(C*fft2(f)).real)*d**2/np.sqrt(2)
        np.testing.assert_allclose(value,direct,rtol=1e-12,atol=1e-12)


def test_mask_functional_finite_difference():
    n,L,order = 35,10.,3
    z, result, W = calculate(order,n,L)
    d = L/n
    q = 2*np.pi*fftfreq(n,d)
    p = np.hypot(q[:,None],q[None,:])
    C = -np.pi*p*(2+.005*p)/(1+.005*p)**2
    bx,by,sw = source_grid(order,2*order)
    phase = np.exp(-1j*((bx[:,None,None]+L/2)*q[:,None]+(by[:,None,None]+L/2)*q[None,:]))
    G = ifft2(phase*np.exp(-.16**2*p*p/2)).real/d**2
    direction = np.exp(-(z[:,None]**2+(z[None,:]+.5)**2))
    def action(amp):
        f = (cap_filter(z)[None,:]+amp*direction)*G
        return -np.sum(sw[:,None,None]*f*ifft2(C*fft2(f)).real)*d**2/np.sqrt(2)
    step = 1e-5
    measured = (action(step)-action(-step))/(2*step)
    predicted = d**2*np.sum(direction*result['Wchi_ket'])
    np.testing.assert_allclose(action(0),W,rtol=1e-12)
    np.testing.assert_allclose(predicted,measured,rtol=1e-8,atol=1e-10)
