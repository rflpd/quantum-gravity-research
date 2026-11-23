"""Fixed-flat source derivatives; Ward use requires matching covariance transport."""
import numpy as np
from scipy.fft import fft, ifft, fft2, ifft2, fftfreq

from holographic_bulk_heat_preparation import cap_filter, GAP
from holographic_bulk_metric import source_grid
from holographic_bulk_source_density import ket_density


def mask_gradient(y):
    t = (-np.asarray(y)-GAP/2)/(GAP/2)
    inside = (t > 0) & (t < 1)
    safe = np.where(inside, t, .5)
    chi = cap_filter(y)
    return np.where(inside, -2/GAP*chi*(1-chi)*
                    (safe**-2+(1-safe)**-2), 0.)


def source_derivative(centers, size, length, epsilon=.005):
    d = length/size
    coords = np.arange(size)*d-length/2
    q = 2*np.pi*fftfreq(size, d)
    p = np.hypot(q[:,None], q[None,:])
    C = -np.pi*p*(2+epsilon*p)/(1+epsilon*p)**2
    effective = np.exp(-.16**2*q*q)@C/length
    phases = np.exp(-1j*(np.asarray(centers)[:,None]+length/2)*q)
    f = cap_filter(coords)*ifft(phases*np.exp(-.16**2*q*q/2), axis=1).real/d
    cf = ifft(effective*fft(f, axis=1), axis=1).real
    return -d*np.sum(f*cf, axis=1)/np.sqrt(2)


def calculate(source=12, size=257, length=10., epsilon=.005):
    d = length/size
    coords = np.arange(size)*d-length/2
    q = 2*np.pi*fftfreq(size, d)
    qx, qy = q[:,None], q[None,:]
    p = np.hypot(qx,qy)
    C = -np.pi*p*(2+epsilon*p)/(1+epsilon*p)**2
    chi = cap_filter(coords)[None,:]
    bx, by, sw = source_grid(source, 2*source)
    mask = np.zeros((size,size))
    W = 0.
    for start in range(0, len(sw), 8):
        sl = slice(start, start+8)
        phases = np.exp(-1j*((bx[sl,None,None]+length/2)*qx
                            +(by[sl,None,None]+length/2)*qy))
        G = ifft2(phases*np.exp(-.16**2*p*p/2)).real/d**2
        f = chi*G
        cf = ifft2(C*fft2(f)).real
        mask -= np.sqrt(2)*np.sum(sw[sl,None,None]*G*cf, axis=0)
        W -= float(np.sum(sw[sl,None,None]*f*cf)*d**2/np.sqrt(2))
    wj = source_derivative(coords, size, length, epsilon)
    _, jx, jy = ket_density(coords[:,None], coords[None,:])
    fx = .5*wj[None,:]*jx
    fy = .5*(wj[None,:]*jy+mask*mask_gradient(coords)[None,:])
    reflection = (-np.arange(size))%size
    result = dict(WJ_ket=wj, Wchi_ket=mask,
                  force_x=fx+fx[:,reflection], force_y=fy-fy[:,reflection])
    return coords, result, W
