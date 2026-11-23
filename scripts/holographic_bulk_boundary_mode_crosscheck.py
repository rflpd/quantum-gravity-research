"""Oblique mixed modes checked against separately evaluated 2D metric kernels."""
import json
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_boundary_modes import calculate


def direct_force():
    nx,ny,L=129,1537,10.
    dx,dy=L/nx,L/ny
    x=np.arange(nx)*dx-L/2
    y=np.arange(ny)*dy-L/2
    kx=2*np.pi*fftfreq(nx,dx)[:,None]
    ky=2*np.pi*fftfreq(ny,dy)[None,:]
    p=np.hypot(kx,ky)
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    chi=cap_filter(y)[None,:]
    Q=2*np.pi/10
    bx,by,w=source_grid(12,24)
    vx=np.sin(Q*x[:,None])*np.cos(Q*y)
    vy=np.cos(Q*x[:,None])*np.sin(Q*y)
    divergence=Q*np.cos(Q*x[:,None])*np.cos(Q*y)
    vbx=np.sin(Q*bx)*np.cos(Q*by)
    vby=np.cos(Q*bx)*np.sin(Q*by)
    divb=Q*np.cos(Q*bx)*np.cos(Q*by)
    heat=np.zeros(2)
    cov=np.zeros(2)
    for start in range(0,len(w),8):
        sl=slice(start,start+8)
        phase=np.exp(-1j*((bx[sl,None,None]+L/2)*kx+(by[sl,None,None]+L/2)*ky))
        Gh=phase*np.exp(-.16**2*p*p/2)
        G=ifft2(Gh).real/(dx*dy)
        f=chi*G
        Cfh=C*fft2(f)
        Cf=ifft2(Cfh).real
        weight=w[sl,None,None]*dx*dy
        for axis,(momentum,velocity,center_velocity) in enumerate(((kx,vx,vbx),(ky,vy,vby))):
            gradient=ifft2(1j*momentum*Gh).real/(dx*dy)
            cov_gradient=ifft2(1j*momentum*Cfh).real
            tangent=(velocity-center_velocity[sl,None,None])*gradient+.5*(divergence+divb[sl,None,None])*G
            heat[axis]+=4*np.sum(weight*chi*tangent*Cf)
            cov[axis]+=4*np.sum(weight*f*(velocity*cov_gradient+.5*divergence*Cf))
    return dict(heat=heat.tolist(),covariance=cov.tolist(),
                force_imag=(-(heat+cov)/(2*np.sqrt(2))).tolist())


if __name__=='__main__':
    Q=2*np.pi/10
    direct=direct_force()
    mixed=calculate(Q,Q,source=12,size=1537)
    force_error=float(np.linalg.norm(np.array(direct['force_imag'])-mixed['force_imag'])/
                      np.linalg.norm(mixed['force_imag']))
    field_path=ROOT/'data/derived/holographic-bulk-weyl-trace-field-v1/fields.npz'
    with np.load(field_path,allow_pickle=False) as field:
        z=field['coordinates']
        projected=float((10/257)**2*np.sum(field['identity_trace']*np.cos(Q*z[:,None])*np.cos(Q*z[None,:])))
    coarse=calculate(Q,Q,source=12,size=257)
    trace_error=abs(projected/coarse['identity_trace']-1)
    omitted=-np.array(direct['heat'])/(2*np.sqrt(2))
    omitted_error=float(np.linalg.norm(omitted-mixed['force_imag'])/np.linalg.norm(mixed['force_imag']))
    gates=dict(force=bool(force_error<1e-3),trace=bool(trace_error<1e-3),
               covariance_negative=bool(omitted_error>.01))
    paths=['scripts/holographic_bulk_boundary_mode_crosscheck.py',
           'scripts/holographic_bulk_boundary_modes.py','scripts/holographic_bulk_boundary_reconstruction.py',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py',
           'scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_radial_source_contraction.py']
    report=dict(direct=direct,mixed=mixed,force_relative_error=force_error,
                direct_trace_projection=projected,mixed_coarse=coarse,
                trace_relative_error=trace_error,covariance_omission_error=omitted_error,gates=gates,
                field_sha256=sha(field_path),provenance={p:sha(ROOT/p) for p in paths},
                scope='One oblique mode; different transverse domains checked to tolerance, not external review')
    payload=json.dumps(report,indent=2,allow_nan=False)+'\n'
    out=ROOT/'data/derived/holographic-bulk-boundary-mode-crosscheck-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        handle.write(payload)
    print(payload)
    if not all(gates.values()):
        raise SystemExit('Mode crosscheck failed; retained')
