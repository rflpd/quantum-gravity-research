"""X-dependent weak source probes with interior y support and continuous kx."""
import numpy as np
from scipy.fft import fft, ifft, fftfreq
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_source_ward_stable import log_gradient
from holographic_bulk_radial_source_contraction import grid


def bump(y, radius=2.):
    y=np.asarray(y)
    t=y/radius
    inside=np.abs(t)<1
    u=np.where(inside,1-t*t,1.)
    value=np.where(inside,np.exp(1-1/u),0.)
    derivative=np.where(inside,-2*y/radius**2*value/u**2,0.)
    return value,derivative


def effective(q, transfer, order=96):
    positive,weights=grid((0.,1.,48.),(16,order))
    k=np.concatenate((-positive,positive))
    w=np.concatenate((weights,weights))
    p=np.hypot(k[:,None],q[None,:])
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    return (w*np.exp(-.16**2/2*(k*k+(k+transfer)**2))/(2*np.pi))@C


def calculate(source=32,size=769,k_order=96):
    if size%2==0:
        raise ValueError('Odd grid required')
    L=10.
    d=L/size
    y=np.arange(size)*d-L/2
    q=2*np.pi*fftfreq(size,d)
    bx,by,w=source_grid(source,2*source)
    phases=np.exp(-1j*(by[:,None]+L/2)*q)
    evolved=phases*np.exp(-.16**2*q*q/2)
    G=ifft(evolved,axis=1).real/d
    dG=ifft(-1j*q*evolved,axis=1).real/d
    f=cap_filter(y)*G
    fh=fft(f,axis=1)
    cf=ifft(effective(q,0.,k_order)*fh,axis=1).real
    WJ=-d*np.sum(f*cf,axis=1)/np.sqrt(2)
    WJprime=-np.sqrt(2)*d*np.sum(cap_filter(y)*dG*cf,axis=1)
    sx,sy=log_gradient(bx,by)
    b,db=bump(by)
    vy=by*b
    dvy=b+by*db
    gy,_=bump(y)
    mask_vector=y*gy*mask_gradient(y)
    rows=[]
    for Q in (2*np.pi/L,4*np.pi/L):
        cosine,sine=np.cos(Q*bx),np.sin(Q*bx)
        xscore=float(2*np.sum(w*WJ*sine*b*sx))
        xibp=float(-2*np.sum(w*WJ*Q*cosine*b))
        yscore=float(2*np.sum(w*WJ*cosine*vy*sy))
        yibp=float(-2*np.sum(w*cosine*(dvy*WJ+vy*WJprime)))
        shifted=ifft(effective(q,Q,k_order)*fh,axis=1).real
        mask=float(-2*np.sqrt(2)*d*np.sum(w[:,None]*cosine[:,None]*G*shifted*mask_vector))
        rows.append(dict(transfer=Q,x_score=xscore,x_ibp=xibp,
                         y_score=yscore,y_ibp=yibp,mask=mask,
                         y_total_score=yscore+mask,y_total_ibp=yibp+mask))
    return dict(source=source,size=size,k_order=k_order,rows=rows)
