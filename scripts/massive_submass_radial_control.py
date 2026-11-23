#!/usr/bin/env python3
"""Fixed Schwarzschild submass scalar modes, not gravitational response."""

import json
from pathlib import Path
import numpy as np
from numpy.polynomial import polynomial as p
from scipy.integrate import solve_ivp
from massive_horizon_channel_gate import ROOT, sha, source


def at(a, n):
    return a[n] if n < len(a) else 0


def outer_series(m, w, ell, order=6):
    if not 0 < w < m or ell < 0 or int(ell) != ell:
        raise ValueError('Require 0<omega<m and nonnegative integer ell')
    f = np.array([1., -2.])
    f2 = p.polymul(f, f)
    V = p.polymul(f, [m*m, 0, ell*(ell+1), 2])
    q = np.zeros(order+1)
    q[0] = -np.sqrt(m*m-w*w)

    def residual(q):
        derivative = np.r_[0., 0., -p.polyder(q)]
        return p.polyadd(p.polyadd(p.polymul(f2, p.polyadd(p.polymul(q,q),derivative)),
                                   p.polymul([0,0,2,-4],q)), p.polyadd([w*w],-V))

    for n in range(1,order+1):
        a = at(residual(q),n)
        q[n] = 1.
        slope = at(residual(q),n)-a
        q[n] = -a/slope
    return q


def horizon_seed(m, w, ell, offset, sign, order=6):
    invr = np.array([(-1.)**n/2**(n+1) for n in range(order+3)])
    f = p.polyadd([1.], -2*invr)
    V = p.polymul(f,p.polyadd([m*m],p.polyadd(ell*(ell+1)*p.polymul(invr,invr),
                                             2*p.polypow(invr,3))))
    A = p.polymul(f,f)
    B = p.polyadd(p.polymul(f,p.polyder(f)),2j*sign*w*f)
    c = np.zeros(order+1,dtype=complex)
    c[0] = 1
    for n in range(1,order+1):
        residual = p.polyadd(p.polyadd(p.polymul(A,p.polyder(c,2)),
                                       p.polymul(B,p.polyder(c))),-p.polymul(V,c))
        c[n] = -at(residual,n)/(n*n/4+1j*sign*w*n)
    r = 2+offset
    phase = np.exp(1j*sign*w*(r+2*np.log(r/2-1)))
    amplitude = p.polyval(offset,c)
    return phase*np.array([amplitude, 1j*sign*w*amplitude+(1-2/r)*p.polyval(offset,p.polyder(c))])


def solve(m, w, ell, outer, offset, order):
    def rhs(r,y):
        f = 1-2/r
        V = f*(m*m+ell*(ell+1)/r**2+2/r**3)
        return np.array([y[1]/f,(V-w*w)*y[0]/f])

    def integrate(a,b,y):
        result = solve_ivp(rhs,(a,b),y,method='DOP853',rtol=2e-11,atol=2e-12,dense_output=True)
        if not result.success:
            raise RuntimeError(result.message)
        return result

    inner = 2+offset
    q = p.polyval(1/outer,outer_series(m,w,ell,order))
    inward = integrate(outer,inner,np.array([1.,(1-2/outer)*q]))
    basis = np.column_stack([horizon_seed(m,w,ell,offset,s) for s in (1,-1)])
    coefficients = np.linalg.solve(basis,inward.y[:,-1])
    reflected = coefficients[1]/coefficients[0]
    normalized = inward.sol(3.)/coefficients[0]
    outward = [integrate(inner,3.,basis[:,i]) for i in range(2)]
    reconstructed = outward[0].y[:,-1]+reflected*outward[1].y[:,-1]
    difference = np.linalg.norm(reconstructed-normalized)/max(1.,np.linalg.norm(normalized))
    radii = np.array([inner,2.1,3.,5.,10.])
    samples = inward.sol(radii)/coefficients[0]
    flux = np.imag(np.conj(samples[0])*samples[1])/w
    return dict(m=m,omega=w,ell=ell,outer=outer,offset=offset,order=order,
                reflection=[reflected.real,reflected.imag],
                reflection_modulus_error=abs(abs(reflected)-1),
                mode_at_3=[[z.real,z.imag] for z in normalized],
                direction_difference=float(difference), flux_max=float(max(abs(flux))))


def calculate():
    receipt = source()
    thresholds = dict(mode_spread=2e-6,direction_difference=2e-7,flux=1e-9,reflection=1e-10)
    rows = []
    for m,w,ell in ((.2,.1,0),(.4,.2,1),(.4,.3,2)):
        group = []
        for outer,offset,order in ((60.,.01,4),(90.,.003,6),(120.,.001,6)):
            row = solve(m,w,ell,outer,offset,order)
            group.append(row)
            print(json.dumps(row),flush=True)
        values = [np.array([complex(*z) for z in r['mode_at_3']]) for r in group]
        spread = max(np.linalg.norm(a-b)/max(1.,np.linalg.norm(b)) for a in values for b in values)
        rows.append(dict(settings=[m,w,ell],variants=group,mode_spread=float(spread)))
    passed = all(r['mode_spread']<thresholds['mode_spread'] and all(
        v['direction_difference']<thresholds['direction_difference'] and
        v['flux_max']<thresholds['flux'] and v['reflection_modulus_error']<thresholds['reflection']
        for v in r['variants']) for r in rows)
    return dict(status='SUBMASS_SCALAR_RADIAL_CONTROL_NOT_QUANTUM_GRAVITY',source=receipt,
                script_sha256=sha(Path(__file__).read_bytes()), rows=rows, thresholds=thresholds,
                all_checks_pass=passed, normalization='M=1; horizon incident radial amplitude=1, not KG normalization',
                limitations=['Shared radial ODE, different integration directions; no independent solver.',
                             'Unit reflection and flux alone do not validate boundary accuracy.',
                             'Three fixed modes only; no near-threshold or zero-frequency certification.',
                             'No stress projection, quantum state mode sum, contact terms or gravitational pole.'])


if __name__=='__main__':
    report = calculate()
    output = ROOT/'data/derived/massive-submass-radial-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_checks_pass':report['all_checks_pass'],'report':str(output)}))
    if not report['all_checks_pass']:
        raise AssertionError('Radial checks failed; results retained')
