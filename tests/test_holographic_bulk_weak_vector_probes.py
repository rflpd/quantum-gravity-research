import sys
from pathlib import Path
import numpy as np
from scipy.fft import fft,ifft,fftfreq

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_weak_vector_probes import bump


def test_compact_bump_derivative():
    y=np.linspace(-2.1,2.1,101)
    b,db=bump(y)
    step=1e-6
    measured=(bump(y+step)[0]-bump(y-step)[0])/(2*step)
    np.testing.assert_allclose(db,measured,atol=1e-8)
    assert np.all(b[np.abs(y)>=2]==0)


def test_offdiagonal_transverse_heat_factor():
    n,L=129,10.
    d=L/n
    x=np.arange(n)*d-L/2
    k=2*np.pi*fftfreq(n,d)
    a=.16**2/2
    center=.37
    phases=np.exp(-1j*k*(center+L/2))
    G=ifft(phases*np.exp(-a*k*k)).real/d
    multiplier=-np.pi*np.hypot(k,1.3)*(2+.005*np.hypot(k,1.3))/(1+.005*np.hypot(k,1.3))**2
    CG=ifft(multiplier*phases*np.exp(-a*k*k)).real/d
    for mode in (1,2):
        Q=2*np.pi*mode/L
        direct=d*np.sum(np.cos(Q*x)*G*CG)
        reduced=np.cos(Q*center)*np.sum(np.exp(-a*(k*k+(k+Q)**2))*multiplier)/L
        np.testing.assert_allclose(direct,reduced,rtol=1e-12,atol=1e-12)
