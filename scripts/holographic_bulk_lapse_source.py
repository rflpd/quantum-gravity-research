"""Explicit finite-heat source response to a localized lapse perturbation."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import fft2,ifft2,fftfreq

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_bulk_metric import source_grid
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-lapse-source-v1/report.json'
CONFIGS = ((16,129,1025,3.,5.,12),(24,129,1025,3.,5.,12),
           (16,193,1537,3.,5.,12),(16,193,1537,4.5,7.5,12),
           (16,129,1025,3.,5.,24))


def probe(x,y):
    radius,h = .5,GAP/4
    r = y/h
    inside = np.abs(r)<1
    safe = np.where(inside,1-r*r,1.)
    fy = np.where(inside,np.exp(-1/safe),0.)
    log_first = -2*y/(h*h*safe**2)
    log_second = -2/(h*h*safe**2)-8*y*y/(h**4*safe**3)
    dy = fy*log_first
    dyy = fy*(log_second+log_first**2)
    fx = np.exp(-x*x/(2*radius**2))
    dxx = (x*x/radius**4-1/radius**2)*fx
    return fx*fy,fx*dy,dxx*fy+fx*dyy


def calculate(config):
    source,nx,ny,lx,ly,order = config
    dx,dy = 2*lx/nx,2*ly/ny
    x = (np.arange(nx)-nx//2)*dx
    y = (np.arange(ny)-ny//2)*dy
    X,Y = np.meshgrid(x,y)
    rho2 = (2*np.pi*fftfreq(ny,dy))[:,None]**2+(2*np.pi*fftfreq(nx,dx))[None,:]**2
    rho = np.sqrt(rho2)
    chi = cap_filter(Y)
    selected = np.abs(y)<GAP/4
    xx,yy = X[selected],Y[selected]
    F,Fy,lapF = probe(xx,yy)
    ell,time = .16,.16**2/2
    nodes,weights = leggauss(order)
    times,tw = (nodes+1)*time/2,weights*time/2
    multipliers = np.exp(-(time-times[:,None,None])*rho2)
    bx,eta,sw = source_grid(source,2*source)
    by = -np.abs(eta)
    total = 0.
    for cx,cy,weight in zip(bx,by,sw):
        f = chi*np.exp(-((X-cx)**2+(Y-cy)**2)/(2*ell**2))/(2*np.pi*ell**2)
        Df = ifft2(rho*fft2(f,workers=4),workers=4).real
        adjoint = fft2(chi*Df,workers=4)
        distance2 = (xx-cx)**2+(yy-cy)**2
        one = 0.
        for u,wu,multiplier in zip(times,tw,multipliers):
            g = ifft2(multiplier*adjoint,workers=4).real[selected]
            heat = np.exp(-distance2/(4*u))/(4*np.pi*u)
            hy = -(yy-cy)*heat/(2*u)
            hyy = ((yy-cy)**2/(4*u*u)-1/(2*u))*heat
            dleg = -2*F*hyy-2*Fy*hy-.5*lapF*heat
            one += wu*float(np.sum(g*dleg))*dx*dy
        total += weight*one
    # Two heat legs and two reflected source caps.
    variation = float(4*total)
    return dict(config=list(config),delta_source_D_trace=variation,
                explicit_heat_response=float(np.sqrt(2)*np.pi*variation),
                probe_rows=int(np.count_nonzero(selected)))


def reference_check():
    rng = np.random.default_rng(12013)
    n = 9
    chi = np.diag([1.,1.,.5,0.,0.,0.,.5,1.,1.])
    W = np.diag([0.,0.,0.,.2,.3,.2,0.,0.,0.])
    A = rng.normal(size=(n,n))
    H = (A+A.T)/2
    A = rng.normal(size=(n,n))
    dH = (A+A.T)/2
    A = rng.normal(size=(n,n))
    C = (A+A.T)/2
    J = np.diag(np.linspace(.2,1.,n))
    S = chi@H@J@H@chi
    dS = chi@(dH@J@H+H@J@dH)@chi
    explicit = -np.trace(dS@C)/np.sqrt(2)
    dr = np.trace(dS@C+S@(W@C+C@W))/np.sqrt(2)
    ce = 3.7
    contact = -2*np.pi*ce*np.trace(dS)/np.sqrt(2)
    contact_ref = 2*np.pi*ce*np.trace(dS)/np.sqrt(2)
    return dict(explicit=float(explicit),bilocal_reference=float(dr),
                residual=float(explicit+dr),contact_residual=float(contact+contact_ref),
                support_residual=float(np.linalg.norm(W@chi)))


def make_report():
    with ProcessPoolExecutor(max_workers=5) as pool:
        rows = list(pool.map(calculate,CONFIGS))
    changes = [dict(name=name,relative=abs(row['explicit_heat_response']/rows[0]['explicit_heat_response']-1))
               for name,row in zip(('source','spacing','box','time'),rows[1:])]
    reference = reference_check()
    gates = dict(refinements=max(r['relative'] for r in changes)<.02,
                 nonzero=all(abs(r['explicit_heat_response'])>1e-10 for r in rows),
                 bilocal_reference=abs(reference['residual'])<1e-12,
                 radial_contact=reference['contact_residual']==0.,
                 gap_support=reference['support_residual']==0.)
    paths = ['scripts/holographic_bulk_lapse_source.py','scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py','docs/holographic_bulk_lapse_source_protocol_20261013.md',
             'tests/test_holographic_bulk_lapse_source.py']
    return dict(rows=rows,changes=changes,reference=reference,gates=gates,
                all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
                scope='Explicit preparation variation and reference alternatives only; physical covariance/lapse response not computed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full lapse-source replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
