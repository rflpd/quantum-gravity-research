#!/usr/bin/env python3
"""Direct double-sphere Wick check of saved filtered stress responses."""

import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import sph_harm
from massive_horizon_channel_gate import ROOT,sha

INPUT = ROOT/'data/derived/scalar-filtered-stress-v1/report.json'
INPUT_HASH = 'caddee067c5cce05905b30b6a1a97c64fb303f2dfeb806a206dc17725be86ddd'


def load_input():
    raw = INPUT.read_bytes()
    if sha(raw)!=INPUT_HASH:
        raise ValueError('Saved radial/response input changed')
    result = json.loads(raw)
    if not result['all_checks_pass']:
        raise ValueError('Upstream calculation failed')
    return result


def wick(samples,n,state,polar,selected=None):
    x,wx = leggauss(polar)
    azimuths = 12
    theta = np.repeat(np.arccos(x),azimuths)
    phi = np.tile(np.arange(azimuths)*2*np.pi/azimuths,polar)
    angular_weight = np.repeat(wx*np.sqrt(15/(8*np.pi))*x,azimuths)*2*np.pi/azimuths
    _,frequency_weights = leggauss(n)
    frequency_weights *= .1
    fx,fy,dt_x,dt_y,dp_x,dp_y,occupations,weights = [],[],[],[],[],[],[],[]
    for sample in samples:
        if sample['n']!=n or sample['variant']!=1:
            continue
        ell,index,w = sample['ell'],sample['index'],sample['omega']
        if selected is not None and (ell,index) not in selected:
            continue
        rx,ry = [complex(*z) for z in sample['R']]
        for m in range(-ell,ell+1):
            harmonic = sph_harm(m,ell,phi,theta)
            a,b = rx*np.exp(-3j*w)*harmonic,ry*harmonic
            fx.append(a); fy.append(b)
            dt_x.append(-1j*w*a); dt_y.append(-1j*w*b)
            dp_x.append(1j*m*a); dp_y.append(1j*m*b)
            occupations.append(0. if state=='vacuum' else 1/np.expm1(8*np.pi*w))
            weights.append(frequency_weights[index])
    occupation,weight = np.array(occupations),np.array(weights)
    def contraction(a,b):
        a,b = np.array(a),np.array(b)
        return ((a.T*(weight*(1+occupation)))@b.conj()
                +(a.conj().T*(weight*occupation))@b)
    first = contraction(dt_x,dt_y)*contraction(dp_x,dp_y)
    second = contraction(dt_x,dp_y)*contraction(dp_x,dt_y)
    integrated = [angular_weight@term@angular_weight for term in (first,second)]
    return 2j*np.imag(sum(integrated)),2j*np.imag(integrated[0])


def calculate():
    data = load_input()
    rows = []
    for n in (8,12):
        for state in ('vacuum','unruh_horizon'):
            reference = complex(*next(r['commutator'] for r in data['rows']
                                     if r['n']==n and r['variant']==1 and r['state']==state))
            for polar in (6,10):
                value,omitted = wick(data['samples'],n,state,polar)
                rows.append(dict(n=n,state=state,polar=polar,azimuths=12,
                                 commutator=[value.real,value.imag],reference=[reference.real,reference.imag],
                                 difference=abs(value-reference),
                                 omitted_term_difference=abs(omitted-reference)))
    # A one-frequency-per-sector fixture isolates angular counting from the band sum.
    import scalar_filtered_stress_pilot as original
    subset = [r for r in data['samples'] if r['n']==8 and r['variant']==1]
    masked = [{**r,'R':r['R'] if (r['ell'],r['index']) in ((1,0),(2,1)) else [[0,0],[0,0]]} for r in subset]
    discrete = sum(original.integrate(masked,8,1,'unruh_horizon'))
    discrete_wick,_ = wick(subset,8,'unruh_horizon',6,selected={(1,0),(2,1)})
    discrete_error = abs(discrete-discrete_wick)
    passed = (all(r['difference'] < 1e-22+1e-9*abs(complex(*r['reference'])) for r in rows)
              and discrete_error < 1e-24+1e-9*abs(discrete)
              and all(r['omitted_term_difference']>1e-13 for r in rows))
    return dict(status='WICK_CONTRACTION_CROSSCHECK_NOT_NEW_PHYSICS',input_sha256=INPUT_HASH,
                script_sha256=sha(Path(__file__).read_bytes()),rows=rows,
                discrete_reference=[discrete.real,discrete.imag],discrete_difference=discrete_error,
                all_checks_pass=bool(passed),
                limitations=['Shared KG-normalized radial data and harmonic convention.',
                             'Independent contraction/angular summation, not independent field dynamics.',
                             'Finite filter still excludes full local stress and gravitational response.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-stress-wick-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Wick comparison failed; report retained')
