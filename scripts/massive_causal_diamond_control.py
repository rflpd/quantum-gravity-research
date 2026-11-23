#!/usr/bin/env python3
"""Characteristic radial retarded Green function with analytic controls."""

import json
from pathlib import Path
import numpy as np
from scipy.special import j0,lambertw
from massive_horizon_channel_gate import ROOT,sha,source


def tortoise(r):
    if r<=2:
        raise ValueError('Exterior radius required')
    return r+2*np.log(r/2-1)


def radius(x):
    return 2*(1+lambertw(np.exp(np.asarray(x)/2-1)).real)


def potential(x,ell,m=.4):
    r = radius(x)
    return (1-2/r)*(m*m+ell*(ell+1)/r**2+2/r**3)


def green(t,x,y,n,V):
    if not isinstance(n,int) or n<2:
        raise ValueError('At least two subdivisions required')
    if t<0 or t<abs(x-y):
        return 0.
    u,v = t-(x-y),t+(x-y)
    if u==0 or v==0:
        return .5  # Interior limiting value; theta at the jump is a convention.
    du,dv = u/n,v/n
    mids = y+((np.arange(n)[None,:]+.5)*dv-(np.arange(n)[:,None]+.5)*du)/2
    values = np.broadcast_to(V(mids),mids.shape)
    previous = np.full(n+1,.5)
    for i in range(n):
        current = np.empty(n+1)
        current[0] = .5
        for j in range(n):
            adjacent = previous[j+1]+current[j]
            current[j+1] = adjacent-previous[j]-du*dv*values[i,j]*adjacent/8
        previous = current
    return float(previous[-1])


def calculate():
    receipt = source()
    constant = []
    for mass in (0.,.4,1.):
        for t,dx in ((3.,0.),(3.,2.4),(1.,.9)):
            exact = .5*j0(mass*np.sqrt(t*t-dx*dx))
            vals = [green(t,dx,0.,n,lambda z:mass*mass) for n in (128,256,512)]
            errors = [abs(v-exact) for v in vals]
            constant.append(dict(mass=mass,time=t,separation=dx,exact=float(exact),values=vals,errors=errors))
    x,y = tortoise(4.),tortoise(3.)
    blackhole = []
    for ell in (1,2,3):
        vals = [green(3.,x,y,n,lambda z:potential(z,ell)) for n in (128,256,512)]
        reverse = green(3.,y,x,512,lambda z:potential(z,ell))
        blackhole.append(dict(ell=ell,values=vals,finest_change=abs(vals[-1]-vals[-2]),
                              refinement_ratio=abs((vals[0]-vals[1])/(vals[1]-vals[2])),
                              spatial_reciprocity_error=abs(vals[-1]-reverse)))
    normalization = 4*.5*.5  # 4*d_u*d_v and delta(u)delta(v)=delta(t)delta(x)/2.
    passed = (normalization==1 and all(r['errors'][-1]<2e-6 for r in constant)
              and all(r['finest_change']<2e-6 and 3<r['refinement_ratio']<5
                      and r['spatial_reciprocity_error']<1e-10 for r in blackhole))
    return dict(status='RADIAL_CAUSAL_PROPAGATOR_CONTROL_NOT_STRESS_KERNEL',source=receipt,
                script_sha256=sha(Path(__file__).read_bytes()),constant_controls=constant,blackhole=blackhole,
                subdivisions=[128,256,512],delta_source_coefficient=normalization,
                initial_failed_report='data/derived/massive-causal-diamond-v1/initial_256_failed.json',
                characteristic_domain=dict(time=3.,x=x,y=y,min_x=y-(3-(x-y))/2,max_x=y+(3+(x-y))/2),
                all_checks_pass=bool(passed),
                conventions=['(partial_t^2-partial_x^2+V)Gret=delta(t)delta(x-y).',
                             'u=t-(x-y), v=t+(x-y); interior characteristic data=1/2.',
                             '[psi(t,x),psi(0,y)]=iE; E=-Gret for t>0.'],
                limitations=['Source jump/support imposed analytically, not independently inferred from the mesh.',
                             'Finite-time interior value only; differentiated light-cone distributions not computed.',
                             'Grid differences are diagnostics, not certified error bounds.',
                             'No occupation contraction, full angular reconstruction or gravitational response.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/massive-causal-diamond-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Causal diamond controls failed; report retained')
