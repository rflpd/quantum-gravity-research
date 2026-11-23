#!/usr/bin/env python3
"""Compact-window normalization and analytic time-smearing controls."""

from functools import lru_cache
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import j0,jvp
from massive_horizon_channel_gate import ROOT,sha
from massive_causal_diamond_control import tortoise


@lru_cache(maxsize=1)
def normalization():
    return quad(lambda z:np.exp(-1/(1-z*z)),-1,1,epsabs=1e-13,epsrel=1e-13)[0]


def bump(x,sigma):
    if not np.isfinite(sigma) or sigma<=0:
        raise ValueError('Positive finite width required')
    z = np.asarray(x,dtype=float)/sigma
    result = [np.zeros_like(z) for _ in range(3)]
    mask = abs(z)<1
    y = z[mask]
    d = 1-y*y
    value = np.exp(-1/d)/(sigma*normalization())
    logprime = -2*y/(sigma*d*d)
    logsecond = -2*(1+3*y*y)/(sigma*sigma*d**3)
    result[0][mask] = value
    result[1][mask] = value*logprime
    result[2][mask] = value*(logprime**2+logsecond)
    return result


def fixture(n,m,omega):
    z,w = leggauss(n)
    sigma = .1
    a,ap,app = bump(sigma*z,sigma)
    b = a.copy()
    measure = np.outer(sigma*w,sigma*w)
    tau = 3+sigma*z[:,None]-sigma*z[None,:]
    dx = tortoise(4)-tortoise(3)
    distance = np.sqrt(tau*tau-dx*dx)
    g = .5*j0(m*distance)
    gp = .5*jvp(0,m*distance,1)*m*tau/distance
    gpp = .5*(jvp(0,m*distance,2)*m*m*tau*tau/distance**2
              -jvp(0,m*distance,1)*m*dx*dx/distance**3)
    s = np.cos(omega*tau)
    sp = -omega*np.sin(omega*tau)
    spp = -omega*omega*s
    left = a[:,None]*b[None,:]*(spp*g+s*gpp-2*sp*gp)
    right = b[None,:]*(app[:,None]*s+4*ap[:,None]*sp+4*a[:,None]*spp)*g
    lhs,rhs = float(np.sum(measure*left)),float(np.sum(measure*right))
    return dict(n=n,mass=m,omega=omega,direct=lhs,integrated_by_parts=rhs,error=abs(lhs-rhs),
                cancellation_ratio=float(np.sum(abs(measure*right))/max(abs(rhs),1e-30)))


def calculate():
    rows = [fixture(n,m,w) for n in (128,192,256) for m in (0.,.4,1.) for w in (.2,.7)]
    z,weights = leggauss(128)
    moments = []
    for sigma in (.1,.02):
        a,ap,app = bump(sigma*z,sigma)
        moments.append(dict(sigma=sigma,mass=float(sum(weights*sigma*a)),
                            first_integral=float(sum(weights*sigma*ap)),
                            second_integral=float(sum(weights*sigma*app)),
                            second_moment=float(sum(weights*sigma*(sigma*z)**2*app))))
    margin = 3-2*.1-(tortoise(4)-tortoise(3)+2*.02)
    fine = [r for r in rows if r['n']>=192]
    changes = [abs(fixture(256,m,w)['integrated_by_parts']-fixture(192,m,w)['integrated_by_parts'])
               for m in (0.,.4,1.) for w in (.2,.7)]
    passed = (max(r['error'] for r in fine)<1e-8 and max(changes)<1e-8 and margin>.37
              and all(abs(r['mass']-1)<1e-10 and abs(r['first_integral'])<1e-10
                      and abs(r['second_integral'])<1e-7 and abs(r['second_moment']-2)<1e-9 for r in moments))
    return dict(status='COMPACT_SMEARING_ANALYTIC_CONTROL_NOT_BLACK_HOLE_RESPONSE',
                script_sha256=sha(Path(__file__).read_bytes()),normalization=normalization(),rows=rows,
                moments=moments,radial_lightcone_margin=margin,fine_quadrature_changes=changes,
                initial_failed_report='data/derived/scalar-compact-smearing-v1/initial_96_failed.json',
                thresholds=dict(identity=1e-8,quadrature=1e-8,mass=1e-10,first_moment=1e-10,
                                second_integral=1e-7,second_moment=1e-9),
                all_checks_pass=bool(passed),
                limitations=['Cosine state fixtures and constant potentials, not the black-hole smeared observable.',
                             'Large cancellation can amplify causal-grid error despite accurate quadrature.',
                             'Strict radial lightcone separation only; no coincident metric response.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-compact-smearing-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
    print('max cancellation',max(r['cancellation_ratio'] for r in report['rows']))
    if not report['all_checks_pass']:
        raise AssertionError('Smearing controls failed; report retained')
