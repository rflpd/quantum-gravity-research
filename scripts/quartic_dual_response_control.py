#!/usr/bin/env python3
"""Second parity-even quartic axial response in the source's dual convention."""

import json
from pathlib import Path

import numpy as np
from numpy.polynomial import polynomial as poly

from geometry_bridge_benchmark import ROOT,digest
import local_axial_series as series
import quartic_gr_global_control as gr
from quartic_sign_audit import load_matching


def arrays():
    a0=np.array([1.,-2.])
    a1=np.array([0.])
    u0=np.array([0.,0.,6.,-18.,12.])
    # Source dual lacks the canonical 1/2: alpha2=-4*b2 at M=1.
    u1=np.zeros(12)
    u1[10],u1[11]=4608*24,-2*4608*24
    return a0,a1,u0,u1


def mismatch(omega,settings):
    b=settings['coupling']
    coefficients=arrays()

    def operator(r):
        f=1-2/r
        return f,2/r**2,f*(6/r**2-6/r**3+b*4608*24/r**10)

    def boundary(omega,ell,epsilon,outer,order):
        p,c=series.horizon(coefficients,omega,6,b)
        inner=p/epsilon+poly.polyval(epsilon,poly.polyder(c))/poly.polyval(epsilon,c)
        c=series.outgoing(coefficients,omega,order,b)
        F=sum(v/outer**n for n,v in enumerate(c))
        dF=sum(-n*v/outer**(n+1) for n,v in enumerate(c))
        return inner,1j*omega/(1-2/outer)+dF/F

    return gr.mismatch(omega,settings,operator,boundary)


def calculate():
    load_matching()
    base=dict(match=3.,epsilon=.01,length=60.,angle=.7,order=16,rtol=2e-11)
    variants=[base,{**base,'match':4.,'epsilon':.003,'length':80.,'angle':.9,'order':18}]
    rows=[]
    for variant,settings in enumerate(variants):
        for step in (3e-5,1e-5):
            roots=[gr.solve_case({**settings,'coupling':sign*step},mismatch) for sign in (-1,1)]
            value=-(complex(*roots[1]['omega'])-complex(*roots[0]['omega']))/(8*step)
            rows.append({'variant':variant,'step':step,'roots':roots,'canonical_response':[value.real,value.imag]})
            print(json.dumps({'variant':variant,'step':step,'canonical_response':[value.real,value.imag]}),flush=True)
    values=[complex(*r['canonical_response']) for r in rows]
    spread=max(abs(a-b) for a in values for b in values)
    table=complex(-.199,-.352)
    table_pass=all(abs((v-table).real)<=.0005 and abs((v-table).imag)<=.0005 for v in values)
    passed=spread<1e-5 and table_pass and all(root['root_success'] and root['matching_residual']<1e-7 for row in rows for root in row['roots'])
    return {'status':'CANONICAL_DUAL_QUARTIC_AXIAL_RESPONSE_NOT_FULL_FINITE_MASS',
            'script_sha256':digest(Path(__file__).read_bytes()),
            'dependencies':{name:digest((ROOT/'scripts'/name).read_bytes()) for name in
                            ('local_axial_series.py','quartic_gr_global_control.py','quartic_sign_audit.py')},
            'rows':rows,'spread':spread,'primary_table_reference':[-.199,-.352],
            'primary_table_url':'https://arxiv.org/html/2307.07431v2',
            'published_rounding_match':table_pass,'all_checks_pass':passed,
            'thresholds':{'spread':1e-5,'table_component_difference':.0005,'root_residual':1e-7},
            'full_finite_mass_prediction':None,
            'limitations':['Canonical local vacuum EFT and linear response only, ell=2 axial fundamental.',
                           'The scalar-loop combination still needs an explicit frozen combination and validity check.',
                           'No nonlocal/state-dependent kernel or new-physics claim.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/quartic-dual-response-control-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass']}))
    if not result['all_checks_pass']:
        raise AssertionError('Dual quartic checks failed; result retained')
