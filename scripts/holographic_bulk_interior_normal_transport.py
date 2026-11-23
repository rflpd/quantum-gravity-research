"""Boundary-anchored geodesic extension of the compact radial normal operator."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from holographic_bulk_collar_smear_transport import CollarWeight


def displacement(z,Hzz,Hzi,gradient_Hzz,order=48):
    """Inputs are H=z^2 h and its boundary gradient at fixed boundary point."""
    z=np.asarray(z)
    nodes,weights=leggauss(order)
    s=z[...,None]*(nodes+1)/2
    measure=z[...,None]*weights/2
    radial=z/2*np.sum(measure*Hzz(s)/s,axis=-1)
    tangential=np.sum(measure[...,None]*(Hzi(s)-
                       ((z[...,None]**2-s*s)/(4*s))[...,None]*gradient_Hzz(s)),axis=-2)
    return radial,tangential


def vertex_coefficients(z,Ar,Ai,divAi,radius=.4,order=48):
    """Coefficients of Hzz and Hzi after swapping the collar integrals."""
    z=np.asarray(z)
    nodes,weights=leggauss(order)
    zz=np.zeros_like(z,dtype=float)
    zi=None
    for lower,upper in ((z,np.maximum(z,radius/2)),
                        (np.maximum(z,radius/2),np.full_like(z,radius))):
        r=lower[...,None]+(upper-lower)[...,None]*(nodes+1)/2
        measure=(upper-lower)[...,None]*weights/2
        zz+=np.sum(measure*(r*Ar(r)/2+(r*r-z[...,None]**2)*divAi(r)/4),axis=-1)/z
        part=np.sum(measure[...,None]*Ai(r),axis=-2)
        zi=part if zi is None else zi+part
    return zz,zi


def flow(z,x):
    f=.7*np.cos(.6*x)
    fp=-.42*np.sin(.6*x)
    g=.4*np.sin(.9*x)
    gp=.36*np.cos(.9*x)
    vz=z**3*f
    vx=z*z*g
    derivatives=(3*z*z*f,z**3*fp,2*z*g,z*z*gp)
    return vz,vx,derivatives


def scalar(z,x):
    psi=z*np.exp(-z)*np.cos(.8*x)
    psi_z=(1-z)*np.exp(-z)*np.cos(.8*x)
    psi_x=-.8*z*np.exp(-z)*np.sin(.8*x)
    phi=np.sqrt(z)*psi
    phi_z=np.sqrt(z)*psi_z+psi/(2*np.sqrt(z))
    phi_x=np.sqrt(z)*psi_x
    return psi,psi_z,psi_x,phi,phi_z,phi_x


def exact_operator(amplitude,epsilon=.04,radius=.4,order=64,x=.37,joint=False):
    weight=CollarWeight(epsilon,radius,order)
    r=weight.z
    z=r.copy()
    oldx=np.full_like(z,x)
    for _ in range(8):
        vz,vx,(zz,zx,xz,xx)=flow(z,oldx)
        a,b,c,d=1+amplitude*zz,amplitude*zx,amplitude*xz,1+amplitude*xx
        det=a*d-b*c
        rz=z+amplitude*vz-r
        rx=oldx+amplitude*vx-x
        z-=(d*rz-b*rx)/det
        oldx-=(-c*rz+a*rx)/det
    vz,vx,(zz,zx,xz,xx)=flow(z,oldx)
    a,b,c,d=1+amplitude*zz,amplitude*zx,amplitude*xz,1+amplitude*xx
    det=a*d-b*c
    if joint:
        _,_,_,phi,pz,px=scalar(z+amplitude*vz,oldx+amplitude*vx)
        phi_z=a*pz+c*px
        phi_x=b*pz+d*px
    else:
        _,_,_,phi,phi_z,phi_x=scalar(z,oldx)
    derivative=-phi/(2*r**1.5)+(phi_z*d/det-phi_x*c/det)/np.sqrt(r)
    value=np.sqrt(2*np.pi)*np.sum(weight.measure*weight.base(r)[0]*derivative)
    residual=max(np.max(abs(z+amplitude*vz-r)),np.max(abs(oldx+amplitude*vx-x)))
    return float(value),float(residual)


def predicted(epsilon=.04,radius=.4,order=64,x=.37):
    weight=CollarWeight(epsilon,radius,order)
    z=weight.z
    psi,pz,px,*_=scalar(z,x)
    vz,vx,_=flow(z,x)
    delta_psi=-vz*(pz+psi/(2*z))-vx*px
    return float(-np.sqrt(2*np.pi)*np.sum(weight.measure*weight.base(z)[1]*delta_psi))
