#!/usr/bin/env python3
"""Linear-memory references for captured, uncentered Einstein-delay integrals."""
from decimal import localcontext
import json
from pathlib import Path
import sys
import numpy as np
import scipy
from scipy.interpolate import CubicSpline
from pulsar_sep_phase_replay import hexdecimal
from pulsar_sep_stage import ROOT,digest

OUT=ROOT/'data/derived/pulsar-sep-einstein-v1'


def integral(x,y,second,t0):
    h=np.diff(x)
    pieces=h*(y[:-1]+y[1:])/2-h**3*(second[:-1]+second[1:])/24
    cumulative=np.concatenate((np.zeros(1,dtype=np.longdouble),np.cumsum(pieces,dtype=np.longdouble)))
    i=int(np.searchsorted(x,t0,side='right')-1)
    if not 0<=i<len(h):
        raise ValueError('Reference epoch out of range')
    t=t0-x[i]
    slope=(y[i+1]-y[i])/h[i]-h[i]*(2*second[i]+second[i+1])/6
    partial=y[i]*t+slope*t*t/2+second[i]*t**3/6+(second[i+1]-second[i])*t**4/(24*h[i])
    return cumulative-(cumulative[i]+partial)


def audit():
    record=json.loads((OUT/'checks.json').read_text())
    if record['status']!='CAPTURED_IDENTICAL':
        raise ValueError('Invalid instrumentation')
    for name,sha in record['outputs'].items():
        if digest(OUT/name)!=sha:
            raise ValueError('Capture changed')
    fields=(OUT/'integral-meta.txt').read_text().split()
    n,nt0=int(fields[0]),int(fields[1]);width=int(fields[3])
    if n!=458938 or width!=np.dtype(np.longdouble).itemsize or np.finfo(np.longdouble).nmant!=63 or sys.byteorder!='little':
        raise ValueError('Native capture format unsupported')
    with localcontext() as ctx:
        ctx.prec=120
        t0=np.longdouble(str(hexdecimal(fields[2])))
    raw=np.fromfile(OUT/'integral.bin',dtype=np.longdouble)
    if raw.size!=4*n or not np.all(np.isfinite(raw)):
        raise ValueError('Invalid arrays')
    x,y,second,native=raw.reshape(4,n)
    if np.any(np.diff(x)<=0) or not x[nt0]<=t0<=x[nt0+1]:
        raise ValueError('Ordering/reference bracket')
    independent_coeff=CubicSpline(np.asarray(x-x[0],dtype=float),np.asarray(y,dtype=float),bc_type='natural')
    other_second=independent_coeff(np.asarray(x-x[0],dtype=float),2).astype(np.longdouble)
    references={'same_native_coefficients':integral(x,y,second,t0),
                'scipy_coefficients_native_accumulation':integral(x,y,other_second,t0)}
    results={}
    for name,ref in references.items():
        delta=(ref-native)*np.longdouble('86400e9')
        results[name]=dict(max_absolute_difference_ns=float(np.max(abs(delta))),
                           endpoint_difference_ns=float(delta[-1]),
                           sampled_difference_ns=[float(delta[i]) for i in (0,n//2,n-1)])
    return dict(nodes=n,reference_index=nt0,scipy_version=scipy.__version__,results=results,
                captured_stage='Raw cumulative Einstein integral before truefreq adjustment',
                independently_recomputed_orbit=False,calibration_validated=False,
                reference_precision_limit='Independent spline coefficients use float64; integration uses native long double. No higher-precision/global error certificate.',
                portable_capture=False,byteorder=sys.byteorder,longdouble_bytes=width,
                hashes={str(p.relative_to(ROOT)):digest(p) for p in (OUT/'integral.bin',OUT/'integral-meta.txt',Path(__file__))})


if __name__=='__main__':
    result=audit()
    with (OUT/'comparison.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))
