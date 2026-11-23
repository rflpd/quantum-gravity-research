#!/usr/bin/env python3
"""Integrate the original frequency-weighted equation; shared boundary crosscheck."""

from functools import lru_cache
import json
from pathlib import Path

import sympy as sp

from geometry_bridge_benchmark import ROOT, digest
import quartic_gr_global_control as gr
import quartic_response_control as transformed
from quartic_sign_audit import load_matching


@lru_cache(maxsize=1)
def original_functions():
    r=sp.Symbol('r',positive=True)
    f=1-2/r
    dt=-1024/r**9+1408/r**10
    dr=-4608/r**9+8576/r**10
    s1=(dt+dr)/2
    h=sp.Rational(5,4)
    v0=6/r**2-6/r**3
    v1=-256*(15561+r*(146*6-13509)+9*r**2*(324-8*6))/r**12
    speed1=sp.factor(s1+h*sp.diff(f,r))
    u1=sp.factor(s1*v0+f*v1+h*sp.diff(f*v0,r))
    w1=16128*f/r**8
    expressions=(speed1,sp.diff(speed1,r),u1,w1,sp.diff(w1,r))
    return [sp.lambdify(r,sp.factor(expr),'numpy') for expr in expressions]


def original_mismatch(omega,settings):
    b=settings['coupling']
    speed1,dspeed1,u1,w1,dw1=original_functions()
    _,functions=transformed.prepared_operator()
    transformed_speed1=functions[0]

    def operator(r):
        f=1-2/r
        return f+b*speed1(r),2/r**2+b*dspeed1(r),f*(6/r**2-6/r**3)+b*(u1(r)-omega**2*w1(r))

    def boundary(omega,ell,epsilon,outer,order):
        A,B,C=.5-b/4,-.25-9*b/4,3/8-363*b/64
        p=-1j*omega/A
        c1=(C-A*B*p*(2*p+1))/(A*A*(2*p+1))
        coefficients=transformed.outgoing(omega,order,b)
        F=sum(c/outer**n for n,c in enumerate(coefficients))
        dF=sum(-n*c/outer**(n+1) for n,c in enumerate(coefficients))
        # Psi=w^(-1/4)*phi: reuse only the boundary series, then undo its amplitude change.
        inner=p/epsilon+c1/(1+c1*epsilon)-b*dw1(2+epsilon)/4
        outer_log=1j*omega/(1-2/outer+b*transformed_speed1(outer))+dF/F-b*dw1(outer)/4
        return inner,outer_log

    return gr.mismatch(omega,settings,operator,boundary)


def calculate():
    matching=load_matching()
    upstream=ROOT/'data/derived/quartic-response-control-v1/report.json'
    previous=json.loads(upstream.read_text())
    if previous['script_sha256'] != digest((ROOT/'scripts/quartic_response_control.py').read_bytes()):
        raise ValueError('Upstream response code changed; replay it before comparing')
    for name,expected in previous['dependencies'].items():
        if digest((ROOT/'scripts'/name).read_bytes()) != expected:
            raise ValueError(f'Upstream dependency changed: {name}')
    rows=[]
    for old in previous['rows']:
        settings=old['roots'][0]['settings'].copy()
        step=old['step']
        roots=[gr.solve_case({**settings,'coupling':sign*step},original_mismatch) for sign in (-1,1)]
        derivative=(complex(*roots[1]['omega'])-complex(*roots[0]['omega']))/(2*step)
        difference=abs(derivative-complex(*old['derivative']))
        row={'variant':old['variant'],'step':step,'roots':roots,
             'original_equation_derivative':[derivative.real,derivative.imag],
             'difference_from_transformed_derivative':difference}
        rows.append(row)
        print(json.dumps({key:value for key,value in row.items() if key!='roots'}),flush=True)
    fine=[row for row in rows if row['step']<=3e-4]
    passed=max(row['difference_from_transformed_derivative'] for row in fine)<1e-4 and all(
        root['root_success'] and root['matching_residual']<1e-7 for row in rows for root in row['roots'])
    return {'status':'ORIGINAL_VS_TRANSFORMED_QUARTIC_EQUATION_CONTROL',
            'source':matching['cardoso_kimura_maselli_senatore']['url'],
            'upstream_report_sha256':digest(upstream.read_bytes()),
            'script_sha256':digest(Path(__file__).read_bytes()),
            'dependencies':{name:digest((ROOT/'scripts'/name).read_bytes()) for name in
                            ('quartic_response_control.py','quartic_gr_global_control.py')},
            'rows':rows,'all_checks_pass':passed,
            'thresholds':{'fine_derivative_difference':1e-4,'root_residual':1e-7},
            'physical_heavy_field_QNM_shift':None,
            'limitations':['Shared asymptotic series and integration library: not a fully independent solver.',
                           'Different unspecified higher-order completions at finite coupling; compare derivatives only.',
                           'Published printed-precision discrepancy remains unresolved.',
                           'No cubic sector or complete scalar-loop matching.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/quartic-original-equation-control-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass']}))
    if not result['all_checks_pass']:
        raise AssertionError('Equation comparison failed; report retained')
