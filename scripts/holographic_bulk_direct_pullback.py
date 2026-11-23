"""Direct tangential metric pullback versus independent source-side variation."""
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_weak_vector_probes import bump


def calculate(ny,source=12,nx=129,length=10.):
    if nx%2==0 or ny%2==0:
        raise ValueError('Odd grids required')
    dx,dy=length/nx,length/ny
    x=np.arange(nx)*dx-length/2
    y=np.arange(ny)*dy-length/2
    qx=2*np.pi*fftfreq(nx,dx)[:,None]
    qy=2*np.pi*fftfreq(ny,dy)[None,:]
    p=np.hypot(qx,qy)
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    chi=cap_filter(y)[None,:]
    chip=mask_gradient(y)[None,:]
    b,db=bump(y)
    bx,by,sw=source_grid(source,2*source)
    bb,dbb=bump(by)
    probes=[]
    for Q in (2*np.pi/10,4*np.pi/10):
        for axis in ('x','y'):
            if axis=='x':
                vx=np.sin(Q*x[:,None])*b
                vy=np.zeros_like(vx)
                divergence=Q*np.cos(Q*x[:,None])*b
                vbx=np.sin(Q*bx)*bb
                vby=np.zeros_like(by)
                divb=Q*np.cos(Q*bx)*bb
            else:
                vy=np.cos(Q*x[:,None])*(y*b)
                vx=np.zeros_like(vy)
                divergence=np.cos(Q*x[:,None])*(b+y*db)
                vbx=np.zeros_like(bx)
                vby=np.cos(Q*bx)*by*bb
                divb=np.cos(Q*bx)*(bb+by*dbb)
            probes.append((Q,axis,vx,vy,divergence,vbx,vby,divb))
    totals=np.zeros((4,4))
    for start in range(0,len(sw),8):
        sl=slice(start,start+8)
        phase=np.exp(-1j*((bx[sl,None,None]+length/2)*qx+(by[sl,None,None]+length/2)*qy))
        Gh=phase*np.exp(-.16**2*p*p/2)
        G=ifft2(Gh).real/(dx*dy)
        Gx=ifft2(1j*qx*Gh).real/(dx*dy)
        Gy=ifft2(1j*qy*Gh).real/(dx*dy)
        f=chi*G
        Cfh=C*fft2(f)
        Cf=ifft2(Cfh).real
        Cfx=ifft2(1j*qx*Cfh).real
        Cfy=ifft2(1j*qy*Cfh).real
        WJ=-dx*dy*np.sum(f*Cf,axis=(-2,-1))/np.sqrt(2)
        WJprime=np.sqrt(2)*dx*dy*np.sum(chi*Gy*Cf,axis=(-2,-1))
        w=sw[sl,None,None]*dx*dy
        for index,(_,_,vx,vy,div,vbx,vby,divb) in enumerate(probes):
            tangent=((vx-vbx[sl,None,None])*Gx+(vy-vby[sl,None,None])*Gy
                     +.5*(div+divb[sl,None,None])*G)
            heat=4*np.sum(w*chi*tangent*Cf)
            covariance=4*np.sum(w*f*(vx*Cfx+vy*Cfy+.5*div*Cf))
            source_term=-2*np.sum(sw[sl]*(divb[sl]*WJ+vby[sl]*WJprime))
            mask=-2*np.sqrt(2)*np.sum(w*vy*chip*G*Cf)
            totals[index]+=np.array([heat,covariance,source_term,mask])
    rows=[]
    for probe,(heat,covariance,source_term,mask) in zip(probes,totals):
        metric=-(heat+covariance)/np.sqrt(2)
        source_response=source_term+mask
        rows.append(dict(transfer=probe[0],axis=probe[1],heat=float(heat),
                         covariance=float(covariance),source=float(source_term),mask=float(mask),
                         metric_response=float(metric),source_response=float(source_response),
                         relative_balance=float(abs(metric+source_response)/abs(source_response))))
    return dict(source=source,nx=nx,ny=ny,length=length,rows=rows)
