#!/usr/bin/env python3
"""Interior time derivatives of the radial causal propagator."""

from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import numpy as np
from scipy.special import jvp
import massive_causal_diamond_control as causal
from massive_horizon_channel_gate import ROOT,sha


def stencil(values,h):
    if h<=0 or not np.isfinite(h):
        raise ValueError('Positive finite stencil step required')
    a,b,c,d,e = values
    return np.array([(a-8*b+8*d-e)/(12*h),(-a+16*b-30*c+16*d-e)/(12*h*h)])


def exact(m,t,dx):
    if t<=abs(dx):
        raise ValueError('Interior derivatives only')
    s = np.sqrt(t*t-dx*dx)
    return np.array([.5*jvp(0,m*s,1)*m*t/s,
                     .5*(jvp(0,m*s,2)*m*m*t*t/s**2-jvp(0,m*s,1)*m*dx*dx/s**3)])


def job(args):
    kind,parameter,n,h = args
    x,y,t = causal.tortoise(4.),causal.tortoise(3.),3.
    if t-2*h<=abs(x-y):
        raise ValueError('Stencil touches characteristic; delta terms not implemented')
    V = (lambda z:parameter**2) if kind=='constant' else (lambda z:causal.potential(z,parameter))
    values = [causal.green(t+k*h,x,y,n,V) for k in (-2,-1,0,1,2)]
    derivatives = stencil(values,h)
    row = dict(kind=kind,parameter=parameter,n=n,h=h,values=values,derivatives=derivatives.tolist())
    if kind=='constant':
        expected = exact(parameter,t,x-y)
        row.update(exact=expected.tolist(),errors=abs(derivatives-expected).tolist())
    return row


def calculate():
    jobs = [(kind,p,n,h) for kind,parameters in (('constant',(0.,.4,1.)),('blackhole',(1,2,3)))
            for p in parameters for n in (256,512) for h in (.02,.01)]
    with ProcessPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(job,jobs))
    checks = []
    for kind,parameters in (('constant',(0.,.4,1.)),('blackhole',(1,2,3))):
        for p in parameters:
            group = {(r['n'],r['h']):np.array(r['derivatives']) for r in rows if r['kind']==kind and r['parameter']==p}
            grid = max(float(max(abs(group[512,h]-group[256,h]))) for h in (.02,.01))
            step = max(float(max(abs(group[n,.01]-group[n,.02]))) for n in (256,512))
            checks.append(dict(kind=kind,parameter=p,grid_change=grid,step_change=step,
                               passed=grid<1e-5 and step<1e-6))
    exact_error = max(max(r['errors']) for r in rows if r['kind']=='constant' and r['n']==512)
    return dict(status='INTERIOR_CAUSAL_TIME_DERIVATIVES_NOT_DISTRIBUTIONAL_COMPLETION',
                script_sha256=sha(Path(__file__).read_bytes()),
                propagator_sha256=sha((ROOT/'scripts/massive_causal_diamond_control.py').read_bytes()),
                rows=rows,checks=checks,workers=8,green_evaluations=5*len(jobs),
                max_fine_exact_error=exact_error,
                thresholds=dict(exact=1e-5,grid=1e-5,step=1e-6),
                all_checks_pass=bool(exact_error<1e-5 and all(c['passed'] for c in checks)),
                conventions=['Returned derivatives are d_t Gret, d_t^2 Gret inside the cone.',
                             'For positive time E=-Gret; stationarity gives partial_t partial_tprime E=-E_tt.'],
                limitations=['Stencil/grid comparisons are not rigorous error bounds.',
                             'No differentiation across the light cone and no delta-function contact terms.',
                             'No stress contraction or gravitational pole computed here.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/massive-causal-derivative-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Derivative checks failed; report retained')
