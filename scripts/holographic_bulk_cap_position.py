"""Periodic-box full cap metric pilot with separate numerical refinements."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import fft2,ifft2,fftfreq

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-position-v2/report.json'
POINTS = ((0.,0.),(.375,.375))


def wall_slope(a,tx,ty,kx,ky,zero,dx):
    A,Tx,Ty = fft2(a),fft2(tx),fft2(ty)
    p2 = kx*kx+ky*ky
    safe = np.where(p2>0,p2,1.)
    dot = kx*Tx+ky*Ty
    xx = A*kx*kx/safe-16j*np.pi*(2*kx*Tx-dot)/safe
    yy = A*ky*ky/safe-16j*np.pi*(2*ky*Ty-dot)/safe
    xy = A*kx*ky/safe-16j*np.pi*(kx*Ty+ky*Tx)/safe
    for v,c in zip((xx,xy,yy),(zero[0,0],zero[0,1],zero[1,1])):
        v[0,0] = c/dx**2
    real_fields = np.array([ifft2(v).real for v in (xx,xy,yy)])
    xx,xy,yy = [fft2(v) for v in real_fields]
    residual = [1j*(kx*xx+ky*xy-kx*A)-16*np.pi*Tx,
                1j*(kx*xy+ky*yy-ky*A)-16*np.pi*Ty]
    scale = max(np.linalg.norm(A),16*np.pi*np.linalg.norm(Tx),16*np.pi*np.linalg.norm(Ty),1e-30)
    return real_fields,float(max(np.linalg.norm(v) for v in residual)/scale),float(abs(np.trace(zero)-A[0,0].real*dx**2)/max(abs(np.trace(zero)),1e-30))


def reconstruct(config):
    N,L,source,radial = config
    w,z,ell = .08,.2,.16
    dx = 2*L/N
    axis = dx*(np.arange(N)-N//2)
    X,Y = np.meshgrid(axis,axis)
    kx,ky = np.meshgrid(2*np.pi*fftfreq(N,dx),2*np.pi*fftfreq(N,dx))
    rho = np.hypot(kx,ky)
    nodes,weights = leggauss(radial)
    depths = (z+w)/2+(z-w)*nodes/2
    rw = (z-w)*weights/2*(z*z/depths-depths)/2
    phases = []
    for px,py in POINTS:
        phases.append(np.exp(1j*(kx*(px+dx*(N//2))+ky*(py+dx*(N//2))))/N**2)
    # Include reflected observation points to recover the bra radial term.
    phases = np.array(phases+[np.exp(1j*(kx*(px+dx*(N//2))+ky*(-py+dx*(N//2))))/N**2 for px,py in POINTS])
    maps = []
    for t in depths:
        base = np.sqrt(2*np.pi*t)*np.exp(-rho*t)
        maps.extend([phases*base,phases*base*(1/(2*t)-rho),phases*base*(1j*kx),phases*base*(1j*ky)])
    maps = np.array(maps).reshape(radial*4*4,N*N)
    wallbase = np.sqrt(2*np.pi*w)*np.exp(-rho*w)
    wallfactors = [wallbase,wallbase*(1/(2*w)-rho),wallbase*1j*kx,wallbase*1j*ky]
    bx,by,sw = source_grid(source,2*source)
    by = -np.abs(by)
    wall = np.zeros((3,N,N))
    bulk = np.zeros((radial,3,4))
    power = np.zeros((N,N))
    for start in range(0,len(sw),8):
        stop = min(start+8,len(sw))
        f = np.exp(-((X-bx[start:stop,None,None])**2+(Y-by[start:stop,None,None])**2)/(2*ell**2))/(2*np.pi*ell**2)*cap_filter(Y)
        F = fft2(f,axes=(-2,-1))
        if N%2 == 0:
            F[:,N//2,:] = 0
            F[:,:,N//2] = 0
        ww = sw[start:stop]
        fields = [ifft2(F*v,axes=(-2,-1)).real for v in wallfactors]
        v,dz,xx,yy = fields
        common = dz*dz+xx*xx+yy*yy-.75/w**2*v*v
        for out,term in zip(wall,(dz*dz-.5*common,dz*xx,dz*yy)):
            out += -np.sqrt(2)*np.einsum('b,bij->ij',ww,term)
        power += np.einsum('b,bij->ij',ww,np.abs(F)**2)
        values = (maps@F.reshape(stop-start,N*N).T).real.reshape(radial,4,4,stop-start)
        v,dz,xx,yy = [values[:,i] for i in range(4)]
        common = dz*dz+xx*xx+yy*yy-.75/depths[:,None,None]**2*v*v
        for j,term in enumerate((xx*xx-.5*common,xx*yy,yy*yy-.5*common)):
            bulk[:,j] += -np.sqrt(2)*np.einsum('rpb,b->rp',term,ww)
    reflect = (2*(N//2)-np.arange(N))%N
    wall = np.array([v+sign*v[reflect,:] for v,sign in zip(wall,(1,1,-1))])
    spectrum = (power+power[(-np.arange(N))%N,:])*dx**4/(2*L)**2
    safe = np.where(rho>0,rho,1.)
    C = 16*np.pi**2/np.sqrt(2)
    spectral = C*spectrum*np.exp(-2*w*rho)
    zero = np.array([[np.sum(spectral*(1-2*w*kx*kx/safe)),np.sum(spectral*(-2*w*kx*ky/safe))],
                     [np.sum(spectral*(-2*w*kx*ky/safe)),np.sum(spectral*(1-2*w*ky*ky/safe))]])
    Pi,residual,trace_error = wall_slope(-16*np.pi*w*wall[0],wall[1],wall[2],kx,ky,zero,dx)
    # Mirror the ket stress at the reflected observation point.
    total = bulk[:,:,:2]+bulk[:,:,2:]*np.array([1.,-1.,1.])[None,:,None]
    forcing = 16*np.pi*np.stack((total[:,2],-total[:,1],total[:,0]),axis=1)
    radial_term = np.einsum('r,rjp->jp',rw,forcing)
    slopes = np.einsum('jxy,pxy->jp',fft2(Pi,axes=(-2,-1)),phases[:2]).real
    h = ((z*z-w*w)/(2*w)*slopes+radial_term)/z**2
    return dict(config=list(config),metric=h.T.tolist(),wall_residual=residual,zero_trace_error=trace_error,zero_slope=zero.tolist())


def make_report():
    configs = [(189,6.,16,12),(255,6.,16,12),(255,6.,24,12),(341,6.*341/255,16,12),(255,6.,16,8)]
    with ProcessPoolExecutor(max_workers=3) as pool:
        runs = list(pool.map(reconstruct,configs))
    base = np.array(runs[1]['metric'])
    def distance(r):
        delta = np.array(r['metric'])-base
        weights = np.array([1.,2.,1.])
        return float(np.sqrt(np.sum(weights*delta*delta)/np.sum(weights*base*base)))
    errors = {name:distance(runs[i]) for name,i in (('grid',0),('source',2),('box',3),('radial',4))}
    gates = dict(grid=errors['grid']<.01,source=errors['source']<.01,box=errors['box']<.01,
                 radial=errors['radial']<1e-4,wall=max(r['wall_residual'] for r in runs)<1e-10,
                 zero_trace=max(r['zero_trace_error'] for r in runs)<1e-10)
    paths = ['scripts/holographic_bulk_cap_position.py','scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py','docs/holographic_bulk_cap_position_refinement_protocol_20261013.md',
             'tests/test_holographic_bulk_cap_position.py']
    return dict(runs=runs,relative_changes=errors,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full position pilot replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
