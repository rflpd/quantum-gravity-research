#!/usr/bin/env python3
"""Two-mode operator checks for a future continuum stress response."""

import json
from pathlib import Path
import numpy as np
from massive_horizon_channel_gate import ROOT, sha
from axial_scalar_projection_control import coefficient


def scattering_angular(li,mi,lj,mj):
    return (-1.)**mi*coefficient(li,-mi,lj,mj)


def analytic(t,wi,wj,ni,nj,px,py,sx,sy):
    pair = 2j*(1+ni+nj)*np.imag(px*np.conj(py)*np.exp(-1j*(wi+wj)*t))
    scatter = 2j*(ni-nj)*np.imag(sx*np.conj(sy)*np.exp(1j*(wi-wj)*t))
    return pair+scatter


def thermal(n,cutoff):
    if not np.isfinite(n) or n < 0:
        raise ValueError('Occupation must be finite and nonnegative')
    weights = (n/(1+n))**np.arange(cutoff)
    return weights/weights.sum()


def matrix_check(t,wi,wj,ni,nj,px,py,sx,sy,cutoff):
    # Build ab and a_i^dagger a_j directly in the finite tensor-product basis.
    pair = np.zeros((cutoff**2,cutoff**2),dtype=complex)
    scatter = np.zeros_like(pair)
    for i in range(cutoff):
        for j in range(1,cutoff):
            if i:
                pair[(i-1)*cutoff+j-1,i*cutoff+j] = np.sqrt(i*j)
            if i+1 < cutoff:
                scatter[(i+1)*cutoff+j-1,i*cutoff+j] = np.sqrt((i+1)*j)
    def observable(p,s):
        raw = p*pair+s*scatter
        return raw+raw.conj().T
    x,y = observable(px,sx),observable(py,sy)
    energies = (wi*np.arange(cutoff)[:,None]+wj*np.arange(cutoff)[None,:]).ravel()
    xt = x*np.exp(1j*(energies[:,None]-energies[None,:])*t)
    rho = np.outer(thermal(ni,cutoff),thermal(nj,cutoff)).ravel()
    value = np.sum(rho[:,None]*(xt*y.T-y*xt.T))
    return value,float(max(np.max(abs(x-x.conj().T)),np.max(abs(y-y.conj().T))))


def calculate():
    vertices = (.2+.3j,-.1+.4j,.3-.2j,-.2-.1j)
    rows = []
    for ni,nj in ((0.,0.),(.15,.3),(.3,.15),(.2,.2)):
        for t in (-2.,0.,1.3):
            expected = analytic(t,.2,.3,ni,nj,*vertices)
            for cutoff in (12,20):
                value,hermiticity = matrix_check(t,.2,.3,ni,nj,*vertices,cutoff)
                rows.append(dict(occupations=[ni,nj],time=t,cutoff=cutoff,
                                 value=[value.real,value.imag],expected=[expected.real,expected.imag],
                                 error=abs(value-expected),hermiticity_error=hermiticity))
    fine = max(r['error'] for r in rows if r['cutoff']==20)
    coarse = max(r['error'] for r in rows if r['cutoff']==12)
    px,py,sx,sy = vertices
    reverse = abs(analytic(1.3,.2,.3,.15,.3,px,py,sx,sy)
                  +analytic(-1.3,.2,.3,.15,.3,py,px,sy,sx))
    state_change = abs(analytic(1.3,.2,.3,.15,.3,*vertices)-analytic(1.3,.2,.3,0,0,*vertices))
    return dict(status='BOSE_VERTEX_ALGEBRA_NOT_CONTINUUM_RESPONSE',rows=rows,
                script_sha256=sha(Path(__file__).read_bytes()),
                angular_script_sha256=sha((ROOT/'scripts/axial_scalar_projection_control.py').read_bytes()),
                vertices=[[z.real,z.imag] for z in vertices],frequencies=[.2,.3],
                thresholds=dict(fine=1e-10,coarse=1e-5,reverse=1e-12),
                fine_error=fine,coarse_error=coarse,exchange_time_reversal_error=reverse,
                state_independence_negative_control=state_change,
                all_checks_pass=bool(fine<1e-10 and coarse<1e-5 and reverse<1e-12 and state_change>.001
                                     and all(r['hermiticity_error']==0 for r in rows)),
                limitations=['Arbitrary oscillator occupations/vertices, not a black-hole mode sum.',
                             'Finite Hilbert cutoff checked against exact infinite-oscillator algebra.',
                             'Continuum measures, angular sums, contacts and gravitational response absent.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-stress-bose-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Bose checks failed; report retained')
