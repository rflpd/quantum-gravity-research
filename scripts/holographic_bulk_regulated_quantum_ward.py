"""Actual-source integrated radial Ward contraction with compact normal smearing."""
import numpy as np
from scipy.fft import fft,ifft,fftfreq
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_radial_source_contraction import grid

NORMAL=np.sqrt(2*np.pi)


def cross_kernel(z,p,weight):
    """<psi(z,k) O_w(-k)> and its z derivative from the Dirichlet Green function."""
    p=np.asarray(p)
    shape=p.shape
    flat=p.ravel()
    value=np.zeros_like(flat)
    derivative=np.zeros_like(flat)
    edges=sorted(set((0.,min(z,weight.radius),weight.radius/2,weight.radius)))
    for lo,hi in zip(edges[:-1],edges[1:]):
        if hi<=lo:
            continue
        s,measure=weight.interval(lo,hi)
        density=measure*weight.base(s)[1]
        sign=1 if (lo+hi)/2<z else -1
        for start in range(0,len(flat),2048):
            sl=slice(start,start+2048)
            k=flat[sl,None]
            distance=np.abs(z-s)
            leading=np.exp(-k*distance)
            safe=np.where(k==0,1.,k)
            green=leading*(-np.expm1(-k*(z+s-distance)))/(2*safe)
            green=np.where(k==0,np.minimum(z,s),green)
            dz=(-sign*leading+np.exp(-k*(z+s)))/2
            value[sl]-=NORMAL*(green@density)
            derivative[sl]-=NORMAL*(dz@density)
    return value.reshape(shape),derivative.reshape(shape)


def source_spectrum(source=16,size=769,length=10.,korder=64):
    d=length/size
    y=np.arange(size)*d-length/2
    q=2*np.pi*fftfreq(size,d)
    _,by,w=source_grid(source,2*source)
    G=ifft(np.exp(-1j*(by[:,None]+length/2)*q)*np.exp(-.16**2*q*q/2),axis=1).real/d
    fh=fft(cap_filter(y)*G,axis=1)
    power=2*d/size*np.sum(w[:,None]*abs(fh)**2,axis=0)
    k,wk=grid((0.,1.,48.),(16,korder))
    p=np.hypot(k[:,None],q[None,:])
    measure=(wk*np.exp(-.16**2*k*k)/np.pi)[:,None]*power[None,:]
    return p,measure


def stress(z,p,measure,weight,mass_squared=-.75):
    P,Pz=cross_kernel(z,p,weight)
    field=np.sqrt(z)*P
    radial=np.sqrt(z)*Pz+P/(2*np.sqrt(z))
    Tzz=-np.sqrt(2)*np.sum(measure*(radial*radial-p*p*field*field-mass_squared/z**2*field*field))/2
    Tii=-np.sqrt(2)*np.sum(measure*(-radial*radial-mass_squared/z**2*field*field))
    return float(Tzz),float(Tii),P,Pz


def calculate(radial_order=24,source=16,size=769,korder=64):
    weight=CollarWeight(.04,.4,radial_order)
    p,measure=source_spectrum(source,size,korder=korder)
    rows=[]
    for z in (.03,.08,.16,.28):
        Tzz,Tii,P,Pz=stress(z,p,measure,weight)
        wp=float(weight.base(z)[1])
        # Wick contraction of Ar; the operator-level covariant divergence was tested separately.
        Ar=float(2*NORMAL*wp*np.sum(measure*(Pz+P/(2*z))))
        preparation_divergence=np.sqrt(2)*z**5*Ar/2
        measured=[]
        for step in (1e-5,5e-6):
            plus=stress(z+step,p,measure,weight)[0]
            minus=stress(z-step,p,measure,weight)[0]
            measured.append(z**4*(plus-minus)/(2*step)+z**3*Tii)
        residuals=[abs(v+preparation_divergence)/max(abs(v),abs(preparation_divergence),1e-14) for v in measured]
        rows.append(dict(z=z,Tzz=Tzz,Txx_plus_Tyy=Tii,Ar=Ar,
                         scalar_divergence=measured,preparation_divergence=float(preparation_divergence),
                         relative_balance=residuals))
    return dict(radial_order=radial_order,source=source,size=size,korder=korder,
                spectral_mass=float(np.sum(measure)),rows=rows)
