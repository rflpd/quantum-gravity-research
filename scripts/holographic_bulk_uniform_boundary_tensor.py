"""Independent constant x/y metric derivatives for the regulated comparator."""
import numpy as np
from scipy.fft import fft,ifft,fftfreq
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_radial_source_contraction import grid


def setup(source,size,length,korder):
    if size%2==0:
        raise ValueError('Odd grid required')
    d=length/size
    y=np.arange(size)*d-length/2
    q=2*np.pi*fftfreq(size,d)
    _,by,sw=source_grid(source,2*source)
    phases=np.exp(-1j*(by[:,None]+length/2)*q)
    k,w=grid((0.,1.,48.),(16,korder))
    return d,y,q,sw,phases,k,w/np.pi


def exact(sx,sy,source=16,size=1537,length=10.,korder=96):
    d,y,q,sw,phases,k,w=setup(source,size,length,korder)
    a=.16**2/2
    kscaled=np.exp(-sx)*k
    qscaled=np.exp(-sy)*q
    p=np.hypot(kscaled[:,None],qscaled[None,:])
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    effective=(w*np.exp(-2*a*kscaled*kscaled))@C
    f=cap_filter(y)*ifft(phases*np.exp(-a*qscaled*qscaled),axis=1).real/d
    cf=ifft(effective*fft(f,axis=1),axis=1).real
    return float(-np.sqrt(2)*d*np.sum(sw[:,None]*f*cf))


def calculate(source=16,size=1537,length=10.,korder=96):
    d,y,q,sw,phases,k,w=setup(source,size,length,korder)
    a=.16**2/2
    p=np.hypot(k[:,None],q[None,:])
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    weight=w*np.exp(-2*a*k*k)
    effective=weight@C
    C2=(weight*k*k)@C
    deriv=2*np.pi/(p*(1+.005*p)**3)
    covx=(weight*k*k)@deriv
    covy=q*q*(weight@deriv)
    chi=cap_filter(y)
    Gh=phases*np.exp(-a*q*q)
    f=chi*ifft(Gh,axis=1).real/d
    fh=fft(f,axis=1)
    cf=ifft(effective*fh,axis=1).real
    wspace=sw[:,None]*d
    heatx=float(8*a*np.sum(wspace*f*ifft(C2*fh,axis=1).real))
    heaty=float(8*a*np.sum(wspace*chi*ifft(q*q*Gh,axis=1).real/d*cf))
    covariance_x=float(2*np.sum(wspace*f*ifft(covx*fh,axis=1).real))
    covariance_y=float(2*np.sum(wspace*f*ifft(covy*fh,axis=1).real))
    Bx=-(heatx+covariance_x)/(2*np.sqrt(2))
    By=-(heaty+covariance_y)/(2*np.sqrt(2))
    ket_W=float(-np.sum(wspace*f*cf)/np.sqrt(2))
    return dict(source=source,size=size,length=length,korder=korder,heat=[heatx,heaty],
                covariance=[covariance_x,covariance_y],tensor=[[float(Bx),0.],[0.,float(By)]],
                trace=float(Bx+By),ket_W=ket_W,x_scaling_relative=float(abs(Bx/ket_W-1)))
