#!/usr/bin/env python3
"""Analytic harmonic reduction of the causal state-difference pilot."""

import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from massive_horizon_channel_gate import ROOT,sha
from scalar_stress_wick_control import load_input
from scalar_state_difference_causal_pilot import DERIVATIVE_PATH,DERIVATIVE_HASH
from axial_scalar_projection_control import coefficient

PILOT = ROOT/'data/derived/scalar-state-difference-causal-v1/report.json'
PILOT_HASH = '0bdec7eff7064b558f4dd538a563cd6148c80f283f1ac54e588bcb937aae128d'


def coupling(l,k):
    return sum(abs(coefficient(l,m,k,n))**2 for m in range(-l,l+1) for n in range(-k,k+1))


def occupied_coefficients(data,n,variant):
    _,weights = leggauss(n)
    weights *= .1
    result = {l:np.zeros(3) for l in (1,2)}
    for row in data['samples']:
        if row['n']!=n or row['variant']!=variant:
            continue
        w = row['omega']
        rx,ry = [complex(*z) for z in row['R']]
        z = weights[row['index']]*rx*np.conj(ry)*np.exp(-3j*w)/np.expm1(8*np.pi*w)
        result[row['ell']] += 2*np.real(np.array([z,-1j*w*z,-w*w*z]))
    return result


def calculate():
    data = load_input()
    for path,expected in ((PILOT,PILOT_HASH),(DERIVATIVE_PATH,DERIVATIVE_HASH)):
        if sha(path.read_bytes())!=expected:
            raise ValueError('Frozen comparison input changed')
    pilot = json.loads(PILOT.read_text())
    derivatives = json.loads(DERIVATIVE_PATH.read_text())
    if not pilot['all_checks_pass'] or not derivatives['all_checks_pass']:
        raise ValueError('Upstream controls failed')
    angular = {(l,k):coupling(l,k) for l in (1,2) for k in (1,2,3)}
    rows = []
    for ref in pilot['rows']:
        s = occupied_coefficients(data,ref['n'],ref['variant'])
        terms = []
        for k in (1,2,3):
            d = next(r for r in derivatives['rows'] if r['kind']=='blackhole' and r['parameter']==k
                     and r['n']==ref['grid'] and r['h']==ref['h'])
            g = d['values'][2]
            gp,gpp = d['derivatives']
            terms.append(sum(angular[l,k]*(v[2]*g+v[0]*gpp-2*v[1]*gp)/12 for l,v in s.items()))
        errors = [abs(a-b) for a,b in zip(terms,ref['partner_imaginary_commutators'])]
        rows.append(dict(settings={k:ref[k] for k in ('n','variant','polar','grid','h')},
                         terms=terms,component_errors=errors,total_difference=abs(sum(terms)-ref['imaginary_commutator'])))
    passed = all(max(r['component_errors'])<1e-20 and r['total_difference']<1e-20 for r in rows)
    return dict(status='HARMONIC_REDUCTION_CROSSCHECK_NOT_DISCOVERY',script_sha256=sha(Path(__file__).read_bytes()),
                pilot_sha256=PILOT_HASH,derivative_sha256=DERIVATIVE_HASH,
                couplings={f'{l},{k}':v for (l,k),v in angular.items()},rows=rows,all_checks_pass=passed,
                max_component_error=max(max(r['component_errors']) for r in rows),
                max_total_error=max(r['total_difference'] for r in rows),
                limitations=['Shared radial samples, causal coefficients and harmonic phase convention.',
                             'No new propagator solve, smeared response or metric variation.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-state-harmonic-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Harmonic reduction failed; report retained')
