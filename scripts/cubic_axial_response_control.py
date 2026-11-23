#!/usr/bin/env python3
"""Numerical cubic null-direction and physical-response checks, not new physics."""

from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import polynomial as poly
import sympy as sp

import cubic_axial_operator_control as cubic
import local_axial_series as series
import quartic_gr_global_control as gr
from geometry_bridge_benchmark import ROOT,digest


@lru_cache(maxsize=3)
def prepared(direction):
    if direction not in ('d58','d9','d10'):
        raise ValueError('Unknown source operator')
    e=cubic.expressions()
    r=e['r']
    substitutions={e['g']:2,e['J']:6,**{e[k]:int(k==direction) for k in ('d58','d9','d10')}}
    f=e['f'].subs(substitutions)
    a1=e['shifted_a1'].subs(substitutions)
    U0=e['U0'].subs(substitutions)
    u1=e['shifted_u1'].subs(substitutions)
    t=sp.Symbol('t')
    polynomials=[sp.Poly(sp.expand(v.subs(r,1/t)),t) for v in (f,a1,U0,u1)]
    arrays=[np.array([float(p.nth(n)) for n in range(p.degree()+1)]) for p in polynomials]
    functions=[sp.lambdify(r,sp.factor(v),'numpy') for v in (a1,sp.diff(a1,r),u1)]
    return arrays,functions


def mismatch(omega,settings):
    b=settings['coupling']
    arrays,(a1,da1,u1)=prepared(settings['direction'])

    def operator(r):
        f=1-2/r
        return f+b*a1(r),2/r**2+b*da1(r),f*(6/r**2-6/r**3)+b*u1(r)

    def boundary(omega,ell,epsilon,outer,order):
        p,c=series.horizon(arrays,omega,6,b)
        inner=p/epsilon+poly.polyval(epsilon,poly.polyder(c))/poly.polyval(epsilon,c)
        c=series.outgoing(arrays,omega,order,b)
        F=sum(v/outer**n for n,v in enumerate(c))
        dF=sum(-n*v/outer**(n+1) for n,v in enumerate(c))
        return inner,1j*omega/operator(outer)[0]+dF/F

    return gr.mismatch(omega,settings,operator,boundary)


def calculate():
    source_control=cubic.calculate()
    if not source_control['all_checks_pass']:
        raise ValueError('Cubic symbolic controls failed')
    settings=dict(match=3.,epsilon=.01,length=60.,angle=.7,order=16,rtol=2e-11)
    rows=[]
    for direction in ('d58','d9','d10'):
        for step in (1e-5,3e-6):
            roots=[gr.solve_case({**settings,'direction':direction,'coupling':sign*step},mismatch) for sign in (-1,1)]
            value=(complex(*roots[1]['omega'])-complex(*roots[0]['omega']))/(2*step)
            row={'direction':direction,'step':step,'roots':roots,'derivative':[value.real,value.imag]}
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='roots'}),flush=True)
    values={(row['direction'],row['step']):complex(*row['derivative']) for row in rows}
    null=max(abs(values['d58',step]) for step in (1e-5,3e-6))
    identity=max(abs(values['d10',step]-values['d9',step]/2+1.5*values['d58',step]) for step in (1e-5,3e-6))
    changes={key:abs(values[key,1e-5]-values[key,3e-6]) for key in ('d58','d9','d10')}
    reference=.3736716844180418-.0889623156889357j
    fractional={key:[values[key,3e-6].real/reference.real,values[key,3e-6].imag/reference.imag] for key in ('d9','d10')}
    published={'d9':[21.07,47.53],'d10':[10.54,23.76]}
    difference={key:[v-w for v,w in zip(fractional[key],published[key])] for key in published}
    numeric_pass=null<1e-4 and identity<5e-4 and max(changes.values())<5e-4 and all(
        root['root_success'] and root['matching_residual']<1e-7 for row in rows for root in row['roots'])
    return {'status':'CUBIC_AXIAL_NUMERICAL_PILOT_NOT_COMPLETE_HEAVY_FIELD_MODEL',
            'source':source_control['source'],'source_pdf_sha256':cubic.SOURCE_HASH,
            'script_sha256':digest(Path(__file__).read_bytes()),
            'dependencies':{name:digest((ROOT/'scripts'/name).read_bytes()) for name in
                            ('cubic_axial_operator_control.py','local_axial_series.py','quartic_gr_global_control.py','quartic_horizon_refinement.py')},
            'normalization':'M_BH=1, rg=2; derivative with respect to source epsilon at unit indicated d coefficient',
            'rows':rows,'null_derivative_max':null,'operator_identity_residual_max':identity,'step_changes':changes,
            'fractional_responses':fractional,'published_table1':published,'published_differences':difference,
            'thresholds':{'null_derivative':1e-4,'operator_identity':5e-4,'step_change':5e-4,'root_residual':1e-7},
            'all_numerical_checks_pass':numeric_pass,
            'published_printed_precision_match':all(abs(v)<=.005 for pair in difference.values() for v in pair),
            'physical_heavy_field_QNM_shift':None,
            'limitations':['Only one boundary/contour setting; broader convergence still required.',
                           'Source epsilon normalization, not yet scalar-loop mass matching.',
                           'Finite-coupling roots contain unspecified higher-order terms.',
                           'Known theory calculation, no observation or discovery.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/cubic-axial-response-control-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'numerical_checks_pass':result['all_numerical_checks_pass'],
                      'published_printed_precision_match':result['published_printed_precision_match']}))
