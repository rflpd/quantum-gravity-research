#!/usr/bin/env python3
"""Separated axial bilinear conservation; not a contact-completed kernel."""

import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import sph_harm
from scipy.integrate import solve_ivp
import sympy as sp
from scalar_stress_wick_control import load_input,INPUT_HASH
from axial_scalar_projection_control import coefficient
from massive_horizon_channel_gate import ROOT,sha


def angular_tensor(li,mi,lj,mj,n=24):
    x,weights = leggauss(n)
    theta = np.arccos(x)[:,None]
    phi = (np.arange(16)*2*np.pi/16)[None,:]
    def harmonic(l,m):
        y = sph_harm(m,l,phi,theta)
        derivative = m/np.tan(theta)*y
        if m<l:
            derivative += np.sqrt((l-m)*(l+m+1))*np.exp(-1j*phi)*sph_harm(m+1,l,phi,theta)
        return y,derivative
    yi,di = harmonic(li,mi)
    yj,dj = harmonic(lj,mj)
    # X^{theta phi}=-sqrt(15/(8*pi))*sin(theta)/2, tensor norm=2.
    integrand = -np.sqrt(15/(8*np.pi))*np.sin(theta)*(di*1j*mj*yj+dj*1j*mi*yi)
    return np.sum(weights[:,None]*integrand)*2*np.pi/16/2


def symbolic_identity():
    r,f,fp,wi,wj,li,lj,m = sp.symbols('r f fp wi wj Li Lj mass',nonzero=True)
    a,b,ap,bp = sp.symbols('a b ap bp')
    app = -(2/r+fp/f)*ap-(wi**2/f**2-m**2/f-li/(f*r**2))*a
    bpp = -(2/r+fp/f)*bp-(wj**2/f**2-m**2/f-lj/(f*r**2))*b
    time = (wi+wj)*(wi-wj)*a*b/f
    radial = f*(app*b-bpp*a)+(2*f/r+fp)*(ap*b-bp*a)
    angular = -(li-lj)*a*b/r**2
    return str(sp.simplify(time+radial+angular))


def local_samples(sample):
    w,ell = sample['omega'],sample['ell']
    y = np.array([complex(*z) for z in sample['radial_checks']['mode_at_3']])
    def rhs(r,y):
        f = 1-2/r
        return [y[1]/f,(f*(.16+ell*(ell+1)/r**2+2/r**3)-w*w)*y[0]/f]
    values = {3.:y}
    for sign in (-1,1):
        sol = solve_ivp(rhs,(3.,3.+sign*.001),y,method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
        if not sol.success:
            raise RuntimeError(sol.message)
        for h in (.001,.0005):
            values[3.+sign*h] = sol.sol(3.+sign*h)
    normalized = {}
    for r,(u,v) in values.items():
        norm = np.sqrt(4*np.pi*w)
        normalized[r] = np.array([u/r,(v/(1-2/r)/r-u/r**2)])/norm
    return normalized


def calculate():
    data = load_input()
    selected = [s for s in data['samples'] if s['n']==12 and s['variant']==1]
    radial = {(s['ell'],s['index']):local_samples(s) for s in selected}
    freqs = {s['index']:s['omega'] for s in selected}
    rows = []
    c = coefficient(1,1,2,-1)
    for channel in ('pair','scattering'):
        for i,wi in freqs.items():
            for j,wj in freqs.items():
                a,b = radial[1,i],radial[2,j]
                nu = wi
                if channel=='scattering':
                    a = {r:np.conj(v) for r,v in a.items()}
                    nu = -wi
                # The conjugated harmonic phase cancels from this homogeneous identity.
                for h in (.001,.0005):
                    def flux(r):
                        return r*r*(1-2/r)*c*(a[r][1]*b[r][0]-b[r][1]*a[r][0])
                    time = (nu+wj)*(nu-wj)*c*a[3.][0]*b[3.][0]/(1/3)
                    derivative = (flux(3+h)-flux(3-h))/(2*h*9)
                    angular = -(-4)*c*a[3.][0]*b[3.][0]/9
                    scale = abs(time)+abs(derivative)+abs(angular)
                    rows.append(dict(channel=channel,i=i,j=j,h=h,
                                     scaled_residual=float(abs(time+derivative+angular)/max(scale,1e-30)),
                                     omitted_angular_residual=float(abs(time+derivative)/max(scale,1e-30))))
    angular_errors = [abs(angular_tensor(1,mi,2,-mi)-(-4)/2*coefficient(1,mi,2,-mi)) for mi in (-1,1)]
    exact = symbolic_identity()
    maxima = {str(h):max(r['scaled_residual'] for r in rows if r['h']==h) for h in (.001,.0005)}
    negative = min(r['omitted_angular_residual'] for r in rows)
    passed = exact=='0' and max(angular_errors)<1e-12 and max(maxima.values())<1e-5 and negative>.01
    return dict(status='SEPARATED_AXIAL_BILINEAR_WARD_NOT_FULL_KERNEL',input_sha256=INPUT_HASH,
                script_sha256=sha(Path(__file__).read_bytes()),symbolic_residual=exact,
                angular_errors=angular_errors,rows=rows,maxima=maxima,
                minimum_omitted_angular_residual=negative,all_checks_pass=bool(passed),
                limitations=['Shared radial equation and saved modes; finite differences test derivative implementation.',
                             'First-endpoint bilinear identity; no contact-completed retarded two-point Ward identity.',
                             'No renormalization, metric-source kernel or gravitational pole.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-axial-ward-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Axial Ward check failed; report retained')
