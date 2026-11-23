#!/usr/bin/env python3
"""Interior Chebyshev kernel tables with value and derivative controls."""

from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy.special import j0
import massive_causal_diamond_control as causal
from massive_causal_derivative_control import exact,stencil
from massive_horizon_channel_gate import ROOT,sha

CENTERS = np.array([3.,causal.tortoise(3),causal.tortoise(4)])
WIDTHS = np.array([.2,.02,.02])
POINTS = [(0,0,0),(.23,-.37,.41),(-.61,.54,-.22),(.83,-.79,.67),(-.87,.74,-.63)]


def fast_green(t,x,y,n,ell):
    if t<=abs(x-y):
        raise ValueError('Strict interior required')
    du,dv = (t-x+y)/n,(t+x-y)/n
    mid = y+((np.arange(n)[None,:]+.5)*dv-(np.arange(n)[:,None]+.5)*du)/2
    factors = 1-du*dv*causal.potential(mid,ell)/8
    previous = np.full(n+1,.5)
    for factors_row in factors:
        products = np.cumprod(factors_row)
        forcing = factors_row*previous[1:]-previous[:-1]
        previous = np.r_[.5,products*(.5+np.cumsum(forcing/products))]
    return float(previous[-1])


def coefficients(values):
    n = values.shape[0]
    nodes = ch.chebgauss(n)[0]
    inverse = np.linalg.inv(ch.chebvander(nodes,n-1))
    return np.einsum('ai,bj,ck,ijk->abc',inverse,inverse,inverse,values,optimize=True)


def evaluate(c,point,derivative=0):
    point = np.asarray(point)
    if np.any(abs(point)>1):
        raise ValueError('Outside frozen interpolation box')
    dc = ch.chebder(c,m=derivative,axis=0)/WIDTHS[0]**derivative
    return float(ch.chebval3d(*point,dc))


def sample_job(args):
    ell,grid,n,i,j,k = args
    nodes = ch.chebgauss(n)[0]
    t,x,y = CENTERS+WIDTHS*np.array([nodes[i],nodes[j],nodes[k]])
    return args,fast_green(t,x,y,grid,ell)


def calculate():
    vector_checks = []
    for ell in (1,2,3):
        t,x,y = CENTERS+WIDTHS*np.array(POINTS[1])
        a = fast_green(t,x,y,64,ell)
        b = causal.green(t,x,y,64,lambda z:causal.potential(z,ell))
        vector_checks.append(abs(a-b))
    jobs = [(ell,grid,n,i,j,k) for ell in (1,2,3) for grid in (256,512)
            for n in (6,8) for i in range(n) for j in range(n) for k in range(n)]
    arrays = {(ell,grid,n):np.zeros((n,n,n)) for ell in (1,2,3) for grid in (256,512) for n in (6,8)}
    with ProcessPoolExecutor(max_workers=8) as pool:
        for key,value in pool.map(sample_job,jobs,chunksize=8):
            ell,grid,n,i,j,k = key
            arrays[ell,grid,n][i,j,k] = value
    tables = {key:coefficients(a) for key,a in arrays.items()}
    controls = []
    for ell in (1,2,3):
        for point in POINTS:
            t,x,y = CENTERS+WIDTHS*np.array(point)
            direct = [fast_green(t+d*.01,x,y,512,ell) for d in (-2,-1,0,1,2)]
            target = np.r_[direct[2],stencil(direct,.01)]
            fine = np.array([evaluate(tables[ell,512,8],point,d) for d in range(3)])
            order = np.array([evaluate(tables[ell,512,6],point,d) for d in range(3)])
            coarse = np.array([evaluate(tables[ell,256,8],point,d) for d in range(3)])
            controls.append(dict(ell=ell,point=point,value_and_derivatives=fine.tolist(),
                                 direct_errors=abs(fine-target).tolist(),
                                 order_changes=abs(fine-order).tolist(),grid_changes=abs(fine-coarse).tolist()))
    analytic = []
    nodes = ch.chebgauss(8)[0]
    z = np.meshgrid(nodes,nodes,nodes,indexing='ij')
    tgrid,xgrid,ygrid = [CENTERS[k]+WIDTHS[k]*z[k] for k in range(3)]
    for mass in (.4,1.):
        c = coefficients(.5*j0(mass*np.sqrt(tgrid*tgrid-(xgrid-ygrid)**2)))
        for point in POINTS:
            t,x,y = CENTERS+WIDTHS*np.array(point)
            target = np.r_[.5*j0(mass*np.sqrt(t*t-(x-y)**2)),exact(mass,t,x-y)]
            analytic.append(dict(mass=mass,point=point,errors=abs(np.array([evaluate(c,point,d) for d in range(3)])-target).tolist()))
    passed = (max(vector_checks)<1e-11 and all(max(r['errors'])<1e-7 for r in analytic)
              and all(r['direct_errors'][0]<1e-8 and max(r['direct_errors'][1:])<1e-5
                      and max(r['order_changes'])<1e-5 and max(r['grid_changes'])<1e-5 for r in controls))
    return dict(status='INTERIOR_INTERPOLATION_CONTROL_NOT_SMEARED_RESPONSE',
                script_sha256=sha(Path(__file__).read_bytes()),propagator_sha256=sha((ROOT/'scripts/massive_causal_diamond_control.py').read_bytes()),
                centers=CENTERS.tolist(),widths=WIDTHS.tolist(),workers=8,grid_samples=len(jobs),
                vectorization_errors=vector_checks,analytic=analytic,controls=controls,
                tables=[dict(ell=key[0],grid=key[1],nodes=key[2],coefficients=c.tolist(),values=arrays[key].tolist()) for key,c in tables.items()],
                all_checks_pass=bool(passed),
                limitations=['Five off-node checks per mode, not a uniform certified error bound.',
                             'Same finite-difference scheme for vectorized/reference propagators.',
                             'No extrapolation or light-cone differentiation; not yet the smeared observable.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-causal-interpolation-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_checks_pass':report['all_checks_pass'],'grid_samples':report['grid_samples'],
                      'vectorization_errors':report['vectorization_errors'],
                      'max_direct_error':max(max(r['direct_errors']) for r in report['controls']),
                      'max_order_change':max(max(r['order_changes']) for r in report['controls']),
                      'max_grid_change':max(max(r['grid_changes']) for r in report['controls']),
                      'max_analytic_error':max(max(r['errors']) for r in report['analytic'])},indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Interpolation checks failed; report retained')
