#!/usr/bin/env python3
"""Bare axial variation and filtered equal-time term, not renormalized contact."""

import json
from pathlib import Path
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from massive_horizon_channel_gate import ROOT,sha
from scalar_stress_wick_control import load_input,INPUT_HASH
from axial_scalar_projection_control import coefficient
from scalar_stress_bose_control import scattering_angular,analytic

SOURCE = ROOT/'data/raw/physics-bridge-references/retarded-response-v1/anderson_gr-qc_0209075v1.pdf'
SOURCE_HASH = '4e26dc86db024faff92108bf732c33fe4877a7cd4238a320e51a792234cf2a78'


def bare_variation():
    f,r,s,m,z = sp.symbols('f r sin_theta mass phi',nonzero=True)
    h = sp.Symbol('h')
    p = sp.Matrix(sp.symbols('pt pr ptheta pphi'))
    background = sp.diag(-f,1/f,r*r,r*r*s*s)
    B = (p.T*background.inv()*p)[0]+m*m*z*z
    rows = []
    for a in (0,1):
        metric = background.copy()
        metric[a,3]=metric[3,a]=h
        scalar = (p.T*metric.inv()*p)[0]+m*m*z*z
        tensor = p[a]*p[3]-metric[a,3]*scalar/2
        derivative = sp.simplify(sp.diff(tensor,h).subs(h,0))
        rows.append(dict(component=['tphi','rphi'][a],variation=str(derivative),
                         residual=str(sp.simplify(derivative+B/2))))
    return str(B),rows


def equal_time(data,n,state):
    _,weights = leggauss(n)
    weights *= .1
    lookup = {}
    for row in data['samples']:
        if row['n']!=n or row['variant']!=1:
            continue
        w = row['omega']
        u,v = [complex(*z) for z in row['radial_checks']['mode_at_3']]
        norm = np.sqrt(4*np.pi*w)
        lookup[row['ell'],row['index']] = (w,u/(3*norm),(v-u/9)/norm)
    total = 0j
    for i in range(n):
        wi,ri,rip = lookup[1,i]
        for j in range(n):
            wj,rj,rjp = lookup[2,j]
            ni,nj = (0.,0.) if state=='vacuum' else (1/np.expm1(8*np.pi*wi),1/np.expm1(8*np.pi*wj))
            for mi in (-1,1):
                c = coefficient(1,mi,2,-mi)
                d = scattering_angular(1,mi,2,mi)
                pt = -1j*(wi-wj)*c*ri*rj
                pr = c*(rip*rj-rjp*ri)
                st = 1j*(wi+wj)*d*np.conj(ri)*rj
                sr = d*(np.conj(rip)*rj-np.conj(ri)*rjp)
                total += weights[i]*weights[j]*analytic(0,wi,wj,ni,nj,pt,pr,st,sr)
    return total


def calculate():
    if sha(SOURCE.read_bytes())!=SOURCE_HASH:
        raise ValueError('Causal-response source changed')
    data = load_input()
    B,variations = bare_variation()
    rows = []
    for state in ('vacuum','unruh_horizon'):
        values = [equal_time(data,n,state) for n in (8,12)]
        rows.append(dict(state=state,commutators=[[v.real,v.imag] for v in values],
                         difference=abs(values[1]-values[0]),
                         divergence_delta_coefficient=float((-3j*values[1]).real)))
    passed = (all(v['residual']=='0' for v in variations)
              and all(r['difference']<1e-15+1e-4*abs(complex(*r['commutators'][-1])) for r in rows)
              and all(abs(complex(*r['commutators'][-1]))>1e-15 for r in rows))
    return dict(status='BARE_VARIATION_AND_FILTERED_CONTACT_GATE_NOT_COMPLETION',
                input_sha256=INPUT_HASH,source_sha256=SOURCE_HASH,source_equations=['3.4','3.6','3.9','3.10'],
                script_sha256=sha(Path(__file__).read_bytes()),B=B,variations=variations,rows=rows,
                all_checks_pass=bool(passed),renormalized_contact=None,metric_response=None,
                limitations=['Bare variation holds fixed the field, not the metric-dependent filter or state.',
                             'Equal-time result is a finite filtered T_tA/T_rA projected commutator at r=3.',
                             'Not the distributional local stress commutator or a renormalized seagull.',
                             'Finite gravitational counterterms and self-consistent response remain unspecified.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-axial-contact-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Contact gate failed; report retained')
