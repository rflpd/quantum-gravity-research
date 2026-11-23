#!/usr/bin/env python3
"""Convergence pilot for one published axial quartic EFT response, not UV matching."""

from functools import lru_cache
import json
from pathlib import Path

import numpy as np
import sympy as sp

from geometry_bridge_benchmark import ROOT, digest
import quartic_gr_global_control as gr
from quartic_liouville_control import operator_expressions
from quartic_sign_audit import load_matching


@lru_cache(maxsize=1)
def prepared_operator():
    source=operator_expressions()
    r,M,J=(source[key] for key in ('r','M','J'))
    h=sp.Rational(5,4)*M
    a1=sp.factor((source['speed1']+h*sp.diff(source['f'],r)).subs(M,1))
    u1=sp.factor((sum(source['pieces'].values())+h*sp.diff(source['U0'],r)).subs({M:1,J:6}))
    f=1-2/r
    u0=f*(6/r**2-6/r**3)
    t=sp.Symbol('t')
    polynomials=[sp.Poly(sp.expand(expr.subs(r,1/t)),t) for expr in (f,a1,u0,u1)]
    arrays=[np.array([float(p.nth(n)) for n in range(p.degree()+1)]) for p in polynomials]
    functions=[sp.lambdify(r,expr,'numpy') for expr in (a1,sp.factor(sp.diff(a1,r)),u1)]
    return arrays,functions


def outgoing(omega,order,b):
    arrays,_=prepared_operator()
    a0,a1,u0,u1=arrays
    from numpy.polynomial import polynomial as p
    shift=lambda array,n:np.r_[np.zeros(n),array]
    square=[p.polymul(a0,a0),2*p.polymul(a0,a1)]
    cross=[p.polymul(a0,p.polyder(a0)),p.polyadd(p.polymul(a0,p.polyder(a1)),p.polymul(a1,p.polyder(a0)))]
    P=[shift(v,4) for v in square]
    Q=[p.polyadd(p.polyadd(2*shift(square[k],3),shift(cross[k],4)),-2j*omega*shift(arrays[k],2)) for k in (0,1)]
    V=[-u0,-u1]
    at=lambda array,n:array[n] if 0<=n<len(array) else 0
    coefficients=[np.array([1+0j,0j])]
    for n in range(1,order+1):
        total=np.zeros(2,dtype=complex)
        for j,c in enumerate(coefficients):
            d=np.array([at(P[k],n+3-j)*j*(j-1)+at(Q[k],n+2-j)*j+at(V[k],n+1-j) for k in (0,1)])
            total+=np.array([d[0]*c[0],d[0]*c[1]+d[1]*c[0]])
        coefficients.append(total/(2j*omega*n))
    return np.array([c[0]+b*c[1] for c in coefficients])


def coupled_mismatch(omega,settings):
    b=settings['coupling']
    _,functions=prepared_operator()
    a1,da1,u1=functions

    def operator(r):
        f=1-2/r
        return f+b*a1(r),2/r**2+b*da1(r),f*(6/r**2-6/r**3)+b*u1(r)

    def boundary(omega,ell,epsilon,outer,order):
        A,B,C=.5-b/4,-.25-9*b/4,3/8-33*b/64*11
        # C = (J-3)/8 - 11*(2J+21)*b/64, J=6.
        p=-1j*omega/A
        c1=(C-A*B*p*(2*p+1))/(A*A*(2*p+1))
        coefficients=outgoing(omega,order,b)
        F=sum(c/outer**n for n,c in enumerate(coefficients))
        dF=sum(-n*c/outer**(n+1) for n,c in enumerate(coefficients))
        return p/epsilon+c1/(1+c1*epsilon),1j*omega/operator(outer)[0]+dF/F

    return gr.mismatch(omega,settings,operator,boundary)


def calculate():
    matching=load_matching()
    base=dict(match=3.,epsilon=1e-5,length=40.,angle=.7,order=12,rtol=1e-10)
    variants=[base,{**base,'match':4.,'epsilon':3e-6,'length':60.,'angle':.9,'order':16,'rtol':2e-11}]
    rows=[]
    for variant,settings in enumerate(variants):
        for step in (1e-3,3e-4,1e-4):
            roots=[gr.solve_case({**settings,'coupling':sign*step},coupled_mismatch) for sign in (-1,1)]
            derivative=(complex(*roots[1]['omega'])-complex(*roots[0]['omega']))/(2*step)
            row={'variant':variant,'step':step,'roots':roots,'derivative':[derivative.real,derivative.imag]}
            rows.append(row)
            print(json.dumps({'variant':variant,'step':step,'derivative':row['derivative']}),flush=True)
    fine=[complex(*row['derivative']) for row in rows if row['step']<=3e-4]
    spread=max(abs(a-b) for a in fine for b in fine)
    reference=.3736716844180418-.0889623156889357j
    normalized=[[v.real/reference.real,v.imag/reference.imag] for v in fine]
    reference_pass=all(abs(v[0]-.22)<.015 and abs(v[1]+.64)<.015 for v in normalized)
    printed_precision_pass=all(abs(v[0]-.22)<=.005 and abs(v[1]+.64)<=.005 for v in normalized)
    passed=spread<2e-3 and reference_pass and all(root['root_success'] and root['matching_residual']<1e-7 for row in rows for root in row['roots'])
    return {'status':'LOCAL_QUARTIC_AXIAL_RESPONSE_PILOT_NOT_HEAVY_FIELD_PREDICTION',
            'source':matching['cardoso_kimura_maselli_senatore']['url'],
            'source_pdf_sha256':matching['artifacts']['data/raw/physics-bridge-references/quartic-sign-v1/cardoso_1808.08962v3.pdf'],
            'script_sha256':digest(Path(__file__).read_bytes()),
            'dependencies':{name:digest((ROOT/'scripts'/name).read_bytes()) for name in ('quartic_gr_global_control.py','quartic_liouville_control.py')},
            'rows':rows,'fine_derivative_spread':spread,'fine_fractional_responses':normalized,
            'published_rounded_fractional_response':[.22,-.64],
            'coarse_published_comparison_pass':reference_pass,
            'published_printed_precision_match':printed_precision_pass,
            'thresholds':{'fine_derivative_spread':2e-3,'published_component_difference':.015,'root_residual':1e-7},
            'all_checks_pass':passed,'physical_heavy_field_QNM_shift':None,
            'limitations':['Quartic axial source-coupling derivative only, M=1 ell=2.',
                           'Finite coupling solves resum unspecified higher orders; only the zero-coupling derivative is targeted.',
                           'Rounded published comparison and empirical convergence, not certified error or independent experimental evidence.',
                           'Cubic sector and complete scalar-loop matching are missing.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/quartic-response-control-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass'],'spread':result['fine_derivative_spread']}))
    if not result['all_checks_pass']:
        raise AssertionError('Local response pilot failed; result retained')
