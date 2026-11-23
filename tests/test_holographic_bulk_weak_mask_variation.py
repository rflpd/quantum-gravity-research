"""Independent 2D mask variation versus the mixed continuous-kx contraction."""
import sys
from pathlib import Path
import numpy as np
from scipy.fft import fft,ifft,fft2,ifft2,fftfreq

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_weak_vector_probes import bump,effective
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_metric import source_grid


def test_full_mask_variation_against_two_dimensional_action():
    n,L=257,10.
    d=L/n
    z=np.arange(n)*d-L/2
    q=2*np.pi*fftfreq(n,d)
    p=np.hypot(q[:,None],q[None,:])
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    bx,by,w=source_grid(3,6)
    phases=np.exp(-1j*((bx[:,None,None]+L/2)*q[:,None]
                      +(by[:,None,None]+L/2)*q[None,:]))
    G=ifft2(phases*np.exp(-.16**2*p*p/2)).real/d**2
    Q=2*np.pi/L
    yvector=z*bump(z)[0]*mask_gradient(z)
    direction=np.cos(Q*z[:,None])*yvector[None,:]
    def action(amplitude):
        f=(cap_filter(z)[None,:]+amplitude*direction)*G
        return -2*d*d*np.sum(w[:,None,None]*f*ifft2(C*fft2(f)).real)/np.sqrt(2)
    step=1e-4
    measured=(action(step)-action(-step))/(2*step)
    Gy=ifft(np.exp(-1j*(by[:,None]+L/2)*q)*np.exp(-.16**2*q*q/2),axis=1).real/d
    shifted=ifft(effective(q,Q)*fft(cap_filter(z)*Gy,axis=1),axis=1).real
    predicted=-2*np.sqrt(2)*d*np.sum(w[:,None]*np.cos(Q*bx)[:,None]*Gy*shifted*yvector)
    # Different transverse domains: this is a numerical comparison, not exact algebra.
    np.testing.assert_allclose(predicted,measured,rtol=1e-3,atol=1e-10)
