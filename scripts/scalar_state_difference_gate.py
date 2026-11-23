#!/usr/bin/env python3
"""Exact state-difference algebra and omitted-partner counterexample."""

import json
from pathlib import Path
import sympy as sp
from massive_horizon_channel_gate import ROOT,sha
from scalar_stress_bose_control import analytic


def calculate():
    s = sp.symbols('S0:4',real=True)
    e = sp.symbols('E0:4',real=True)
    d = sp.symbols('D0:4',real=True)
    def commutator(v):
        w = [v[k]+sp.I*e[k]/2 for k in range(4)]
        forward = w[0]*w[1]+w[2]*w[3]
        return sp.expand(forward-sp.conjugate(forward))
    difference = sp.expand(commutator([s[k]+d[k] for k in range(4)])-commutator(s))
    expected = sp.I*(d[0]*e[1]+e[0]*d[1]+d[2]*e[3]+e[2]*d[3])
    exact = sp.simplify(difference-expected)
    quadratic = [sp.diff(difference,a,b) for a in d for b in d]
    # Occupied low-frequency oscillator paired with an unoccupied high-frequency one.
    vertices = (1.,1.,0.,0.)
    baseline = analytic(.7,.2,1.2,0,0,*vertices)
    occupied = analytic(.7,.2,1.2,.1,0,*vertices)
    omitted_partner = occupied-baseline
    # Smooth deltaS does not remove singularities of E: this is a formal algebra
    # check only, not a distribution extension or a black-hole spectral model.
    return dict(status='STATE_DIFFERENCE_SCOPE_GATE_NOT_FULL_RESPONSE',
                script_sha256=sha(Path(__file__).read_bytes()),
                bose_script_sha256=sha((ROOT/'scripts/scalar_stress_bose_control.py').read_bytes()),
                convention='W=S+iE/2, [phi(x),phi(y)]=iE(x,y); jets ordered tt,phiphi,tphi,phit',
                state_difference=str(difference),identity_residual=str(exact),
                second_state_derivatives=[str(v) for v in quadratic],
                omitted_partner_example=dict(wi=.2,wj=1.2,ni=.1,nj=0,time=.7,
                                             delta_commutator=[omitted_partner.real,omitted_partner.imag],
                                             diagnostic_only=True),
                all_checks_pass=bool(exact==0 and all(v==0 for v in quadratic) and abs(omitted_partner)>.1),
                limitations=['Quasifree states with identical field commutator on the same geometry.',
                             'Separated Wick identity; no coincident retarded-product extension proved.',
                             'Oscillator counterexample demonstrates missing coverage, not a black-hole amplitude.',
                             'No metric-state transport, complete commutator or gravitational pole supplied.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-state-difference-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('State-difference gate failed')
