import sys
from pathlib import Path
import numpy as np
from scipy.fft import fft,ifft,fftfreq
from numpy.polynomial.legendre import leggauss

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_curved_source_assembly import heat_parts


def test_shifted_covariance_gradient_term():
    n,L=129,10.
    d=L/n
    x=np.arange(n)*d-L/2
    k=2*np.pi*fftfreq(n,d)
    Q=2*np.pi/L
    center=.37
    a=.16**2/2
    ph=np.exp(-1j*k*(center+L/2))*np.exp(-a*k*k)
    f=ifft(ph).real/d
    df=ifft(1j*k*ph).real/d
    p=np.hypot(k,1.3)
    R=np.pi*p/(1+.005*p)**3
    J=np.pi*.005*((.005*p)**2+4*.005*p+7)/(4*(1+.005*p)**4)
    direct=2*d*np.sum(np.cos(Q*x)*(f*ifft((R+k*k*J)*ph).real/d-df*ifft(1j*k*J*ph).real/d))
    reduced=2*np.cos(Q*center)*np.sum(np.exp(-a*(k*k+(k-Q)**2))*(R+Q*k*J))/L
    np.testing.assert_allclose(direct,reduced,rtol=1e-12,atol=1e-12)


def test_shifted_heat_contraction():
    n,L=129,10.
    d=L/n
    x=np.arange(n)*d-L/2
    k=2*np.pi*fftfreq(n,d)
    Q=2*np.pi/L
    center=.37
    a=.16**2/2
    phase=np.exp(-1j*k*(center+L/2))[None,:]
    C=-np.pi*np.abs(k)*(2+.005*np.abs(k))/(1+.005*np.abs(k))**2
    tangent=heat_parts(k,phase,np.cos(Q*x),d,20)[0][0]
    Cf=ifft(C*phase[0]*np.exp(-a*k*k)).real/d
    direct=d*np.sum(tangent*Cf)
    nodes,weights=leggauss(20)
    reduced=0.
    for node,weight in zip(nodes,weights):
        t=a*(node+1)/2
        reduced+=a*weight/2*np.cos(Q*center)*np.sum(np.exp(-(2*a-t)*k*k-t*(k-Q)**2)*(k*k+(k-Q)**2)*C)/L
    np.testing.assert_allclose(direct,reduced,rtol=1e-12,atol=1e-12)
