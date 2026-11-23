#!/usr/bin/env python3
"""Compare captured natural spline values to SciPy and dense high-precision solves."""
from bisect import bisect_right
from decimal import localcontext
import json
from pathlib import Path
import mpmath
import numpy as np
import scipy
from scipy.interpolate import CubicSpline
from pulsar_sep_phase_replay import hexdecimal
from pulsar_sep_stage import ROOT,digest

OUT=ROOT/'data/derived/pulsar-sep-spline-v1'


def solve(nodes,query,precision):
    ctx=mpmath.mp.clone();ctx.dps=precision
    xs=[ctx.mpf(str(x)) for x,y in nodes];ys=[ctx.mpf(str(y)) for x,y in nodes]
    q=ctx.mpf(str(query)); n=len(xs)
    matrix=ctx.matrix(n); rhs=ctx.matrix(n,1)
    matrix[0,0]=1; matrix[n-1,n-1]=1
    for i in range(1,n-1):
        a=xs[i]-xs[i-1]; b=xs[i+1]-xs[i]
        matrix[i,i-1]=a;matrix[i,i]=2*(a+b);matrix[i,i+1]=b
        rhs[i]=6*((ys[i+1]-ys[i])/b-(ys[i]-ys[i-1])/a)
    second=ctx.lu_solve(matrix,rhs)
    i=min(n-2,max(0,bisect_right(xs,q)-1));h=xs[i+1]-xs[i]
    a=(xs[i+1]-q)/h;b=(q-xs[i])/h
    value=a*ys[i]+b*ys[i+1]+((a**3-a)*second[i]+(b**3-b)*second[i+1])*h*h/6
    return ctx.nstr(value,precision)


def audit():
    receipt=json.loads((OUT/'checks.json').read_text())
    if receipt['status']!='CAPTURED_IDENTICAL':
        raise ValueError('Instrumented baseline differs')
    for name,sha in receipt['outputs'].items():
        if digest(OUT/name)!=sha:
            raise ValueError('Captured artifact changed')
    results=[]
    with localcontext() as ctx:
        ctx.prec=120
        from decimal import Decimal
        for path in sorted(OUT.glob('spline-0-*.tsv')):
            lines=path.read_text().splitlines();h=lines[0].split()
            n=int(h[0]);q,full,window=map(hexdecimal,h[1:])
            nodes=[tuple(map(hexdecimal,line.split())) for line in lines[1:]]
            if len(nodes)!=n or not 2<=n<=256 or any(b[0]<=a[0] for a,b in zip(nodes,nodes[1:])) or not nodes[0][0]<=q<=nodes[-1][0]:
                raise ValueError('Invalid nodes/query')
            origin=nodes[0][0]
            x=np.array([float(a-origin) for a,b in nodes]); y=np.array([float(b) for a,b in nodes])
            independent=float(CubicSpline(x,y,bc_type='natural')(float(q-origin)))
            high50=Decimal(solve(nodes,q,50));high80=Decimal(solve(nodes,q,80))
            results.append(dict(file=path.name,nodes=n,full_window_equal=full==window,
                                native_vs_high80_ns=str((full-high80)*Decimal('86400e9')),
                                scipy_vs_high80_ns=str((Decimal.from_float(independent)-high80)*Decimal('86400e9')),
                                high50_vs_high80_ns=str((high50-high80)*Decimal('86400e9')),
                                sha256=digest(path)))
    if len(results)!=3:
        raise ValueError('Expected first/middle/last final-stage grids')
    return dict(cases=results,scipy_version=scipy.__version__,mpmath_version=mpmath.__version__,
                full_timing_model_validated=False,upstream_node_accuracy_validated=False)


if __name__=='__main__':
    result=audit()
    with (OUT/'comparison.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))
