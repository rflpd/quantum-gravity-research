#!/usr/bin/env python3
"""Isolate source Fourier quadrature and truncation without bulk propagation."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import math
from pathlib import Path
import time
import numpy as np
from holographic_bulk_metric import source_grid
from holographic_bulk_continuum_collar import cap_transform, momentum_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_json_records import write, show

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-regulated-source-inversion-v1'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def case(config):
    order,cutoff=config
    bx,by,_=source_grid(12,24)
    bx=np.tile(bx,2);byall=np.concatenate((by,-by))
    k,wk=momentum_grid(48.,4.,order)
    q,wq=momentum_grid(cutoff,8.,order)
    fy=cap_transform(q,by,ell=.16,order=64)
    fy=np.concatenate((fy,fy.conj()))
    worst=dict(product_error=-1.,x_error=-1.,y_error=-1.)
    for x,y in ((.1,.4),(-.2,.5),(.2,.35)):
        dy=fy*np.exp(1j*q*y)*wq/(2*np.pi)
        got_y=np.sum(dy,axis=1).real
        masks=np.repeat([cap_filter(y),cap_filter(-y)],len(by))
        exact_y=np.exp(-(y-byall)**2/(2*.16**2))/(math.sqrt(2*math.pi)*.16)*masks
        ey=np.max(abs(got_y-exact_y))*math.sqrt(2*math.pi)*.16
        worst['y_error']=max(worst['y_error'],float(ey))
        for shift in (0.,.02,-.02,.0005,-.0005):
            cx=np.exp(-.5*.16**2*k*k+1j*(x-shift-bx[:,None])*k)*wk/(2*np.pi)
            got_x=np.sum(cx,axis=1).real
            exact_x=np.exp(-(x-shift-bx)**2/(2*.16**2))/(math.sqrt(2*math.pi)*.16)
            ex=np.max(abs(got_x-exact_x))*math.sqrt(2*math.pi)*.16
            worst['x_error']=max(worst['x_error'],float(ex))
            err=abs(got_x*got_y-exact_x*exact_y)*(2*np.pi*.16**2)
            i=int(np.argmax(err))
            if err[i]>worst['product_error']:
                worst.update(product_error=float(err[i]),x=x,y=y,shift=shift,
                             center=[float(bx[i]),float(byall[i])],
                             reconstructed=float(got_x[i]*got_y[i]),exact=float(exact_x[i]*exact_y[i]))
    return dict(order=order,cutoff=cutoff,momentum_counts=[len(k),len(q)],
                worst=worst,passes_sampled_input=worst['product_error']<1e-5)

def main():
    start=time.monotonic()
    paths=['scripts/holographic_bulk_regulated_source_inversion.py',
           'scripts/holographic_bulk_continuum_collar.py','scripts/holographic_bulk_metric.py',
           'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_json_records.py',
           'docs/holographic_bulk_regulated_source_inversion_protocol_20261024.md',
           'data/derived/holographic-bulk-regulated-coincidence-v1/report.json']
    hashes={n:sha(ROOT/n) for n in paths}
    OUT.mkdir(parents=True,exist_ok=False)
    tasks=[(o,c) for o in (8,12,16,24) for c in (128.,256.,512.)]
    with ProcessPoolExecutor(max_workers=12) as pool:
        rows=list(pool.map(case,tasks))
    report=dict(inputs=hashes,rows=rows,inputs_unchanged=hashes=={n:sha(ROOT/n) for n in paths},
                workers=12,seconds=time.monotonic()-start,
                scope='Input Fourier inversion only; original source pilot failure retained')
    write(OUT/'report.json',report)
    show(report)

if __name__=='__main__':
    main()
