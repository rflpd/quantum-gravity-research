"""Weak y pairing for the actual-source localized lapse response."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import fft2,ifft2,fftfreq

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_bulk_metric import source_grid
from holographic_bulk_lapse_source import CONFIGS,probe,reference_check
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-lapse-weak-v1/report.json'


def weak_pair(F,Fxx,g,gy,gyy,G,Gy,Gyy):
    return F*(gy*Gy-.5*(gyy*G+g*Gyy))-.5*Fxx*g*G


def calculate(config):
    source,nx,ny,lx,ly,order = config
    dx,dy = 2*lx/nx,2*ly/ny
    x = (np.arange(nx)-nx//2)*dx
    y = (np.arange(ny)-ny//2)*dy
    X,Y = np.meshgrid(x,y)
    ky = (2*np.pi*fftfreq(ny,dy))[:,None]
    rho2 = ky**2+(2*np.pi*fftfreq(nx,dx))[None,:]**2
    rho = np.sqrt(rho2)
    chi = cap_filter(Y)
    selected = np.abs(y)<GAP/4
    xx,yy = X[selected],Y[selected]
    F,_,_ = probe(xx,yy)
    Fxx = (xx*xx/.5**4-1/.5**2)*F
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
            field = multiplier*adjoint
            g,gy,gyy = (ifft2(factor*field,workers=4).real[selected]
                        for factor in (1.,1j*ky,-ky*ky))
            heat = np.exp(-distance2/(4*u))/(4*np.pi*u)
            hy = -(yy-cy)*heat/(2*u)
            hyy = ((yy-cy)**2/(4*u*u)-1/(2*u))*heat
            one += wu*float(np.sum(weak_pair(F,Fxx,g,gy,gyy,heat,hy,hyy)))*dx*dy
        total += weight*one
    variation = float(4*total)
    return dict(config=list(config),delta_source_D_trace=variation,
                explicit_heat_response=float(np.sqrt(2)*np.pi*variation),
                probe_rows=int(np.count_nonzero(selected)))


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
    paths = ['scripts/holographic_bulk_lapse_weak.py','scripts/holographic_bulk_lapse_source.py',
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_lapse_weak_protocol_20261013.md',
             'tests/test_holographic_bulk_lapse_weak.py',
             'data/derived/holographic-bulk-lapse-source-v1/report.json']
    return dict(rows=rows,changes=changes,reference=reference,gates=gates,
                all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
                scope='Weak explicit preparation variation only; not physical covariance response or total energy.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full weak lapse-source replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
