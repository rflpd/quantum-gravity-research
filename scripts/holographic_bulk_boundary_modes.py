"""Matched regulated trace/force modes in a mixed transverse representation."""
import numpy as np
from scipy.fft import fft,ifft,fftfreq
from numpy.polynomial.legendre import leggauss
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_radial_source_contraction import grid
from holographic_bulk_boundary_reconstruction import reconstruct


def transverse(q,Q,korder=96,timeorder=16):
    positive,w=grid((0.,1.,48.),(16,korder))
    k=np.concatenate((-positive,positive))
    w=np.concatenate((w,w))/(2*np.pi)
    a=.16**2/2
    p=np.hypot(k[:,None],q[None,:])
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    R=np.pi*p/(1+.005*p)**3
    J=np.pi*.005*((.005*p)**2+4*.005*p+7)/(4*(1+.005*p)**4)
    cross=w*np.exp(-a*(k*k+(k-Q)**2))
    effective0=(w*np.exp(-2*a*k*k))@C
    effectiveQ=cross@C
    radial=cross@R
    gradient=cross@J
    xgradient=(cross*Q*k)@J
    nodes,weights=leggauss(timeorder)
    heats=[]
    for node,weight in zip(nodes,weights):
        t=a*(node+1)/2
        factor=w*np.exp(-(2*a-t)*k*k-t*(k-Q)**2)
        heats.append((t,a*weight/2,factor@C,(factor*(k*k+(k-Q)**2))@C))
    return effective0,effectiveQ,radial,gradient,xgradient,heats


def calculate(Qx,Qy,source=16,size=769,length=10.,timeorder=16,korder=96):
    if size%2==0 or Qx*Qx+Qy*Qy==0:
        raise ValueError('Odd grid and nonzero real mode required')
    d=length/size
    y=np.arange(size)*d-length/2
    q=2*np.pi*fftfreq(size,d)
    a=.16**2/2
    chi=cap_filter(y)
    chip=mask_gradient(y)
    sigma=np.cos(Qy*y)
    C0,CQ,R,J,XJ,heats=transverse(q,Qx,korder,timeorder)
    bx,by,weights=source_grid(source,2*source)
    heat=covariance=reference=fx=fy=0.
    for start in range(0,len(weights),32):
        sl=slice(start,start+32)
        w=weights[sl]
        cosine=np.cos(Qx*bx[sl])
        phases=np.exp(-1j*(by[sl,None]+length/2)*q)
        Gh=phases*np.exp(-a*q*q)
        G=ifft(Gh,axis=1).real/d
        dG=ifft(-1j*q*Gh,axis=1).real/d
        f=chi*G
        fh=fft(f,axis=1)
        df=ifft(1j*q*fh,axis=1).real
        C0f=ifft(C0*fh,axis=1).real
        CQf=ifft(CQ*fh,axis=1).real
        WJ=-d*np.sum(f*C0f,axis=1)/np.sqrt(2)
        WJprime=-np.sqrt(2)*d*np.sum(chi*dG*C0f,axis=1)
        fx+=float(Qx*np.sum(w*cosine*np.cos(Qy*by[sl])*WJ))
        fy+=float(np.sum(w*cosine*(Qy*np.cos(Qy*by[sl])*WJ+np.sin(Qy*by[sl])*WJprime)))
        fy+=float(np.sqrt(2)*d*np.sum(w[:,None]*cosine[:,None]*np.sin(Qy*y)*chip*G*CQf))
        cov=f*ifft((R+q*q*J+XJ)*fh,axis=1).real
        cov-=df*ifft(1j*q*J*fh,axis=1).real
        covariance+=float(4*d*np.sum(w[:,None]*cosine[:,None]*sigma*cov))
        ix=np.exp(-a*Qx*Qx/2)/(2*np.sqrt(np.pi)*.16)
        reference+=float(4*(7*np.pi*.005/8)*(Qx*Qx+Qy*Qy)*ix*d*
                         np.sum(w[:,None]*cosine[:,None]*sigma*f*f))
        for t,wt,ct,ct2 in heats:
            fieldh=phases*np.exp(-t*q*q)
            field=ifft(fieldh,axis=1).real/d
            lap=ifft(-q*q*fieldh,axis=1).real/d
            varied=-sigma*lap+ifft(q*q*fft(sigma*field,axis=1),axis=1).real
            u0=chi*ifft(np.exp(-(a-t)*q*q)*fft(varied,axis=1),axis=1).real
            u1=chi*ifft(np.exp(-(a-t)*q*q)*fft(sigma*field,axis=1),axis=1).real
            pairing=u0*ifft(ct*fh,axis=1).real+u1*ifft(ct2*fh,axis=1).real
            heat+=float(4*wt*d*np.sum(w[:,None]*cosine[:,None]*pairing))
    trace=-(heat+covariance)/(2*np.sqrt(2))
    alternate=trace+reference/(2*np.sqrt(2))
    force=1j*np.array([fx,fy])
    tensor=reconstruct(trace,force,[Qx,Qy])
    tensor_alt=reconstruct(alternate,force,[Qx,Qy])
    return dict(mode=[Qx,Qy],source=source,size=size,length=length,timeorder=timeorder,korder=korder,
                heat=heat,covariance=covariance,reference=reference,identity_trace=trace,
                curvature_trace=alternate,force_imag=[fx,fy],tensor_identity=tensor.real.tolist(),
                tensor_curvature=tensor_alt.real.tolist(),
                algebra_trace_error=float(abs(np.trace(tensor)-trace)),
                algebra_divergence_error=float(np.linalg.norm(1j*np.array([Qx,Qy])@tensor-force)))
