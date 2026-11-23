#!/usr/bin/env python3
"""Retained dimension-six axial equation, including a field-redefinition null test."""

import json
from pathlib import Path

import sympy as sp

from geometry_bridge_benchmark import ROOT, digest

SOURCE = ROOT/'data/raw/physics-bridge-references/eikonal-hierarchy-v1/derham_2005.13923v3.pdf'
SOURCE_HASH = 'd9e3f8b3c11464121343157907dc04bed89f2dfa6f3f0239660581abb98c01c4'


def expressions():
    r,g,J=sp.symbols('r rg J',positive=True)
    d58,d9,d10=sp.symbols('d58 d9 d10')
    x=r/g
    f=1-g/r
    dt=(-6*d58+9*d10)/x**6+(18*d58+20*d9-17*d10)/(2*x**7)
    dr=(36*d58+108*d9)/x**6+(-66*d58-196*d9+d10)/(2*x**7)
    s1=(dt+dr)/2
    w1=144*(2*d9+d10)*(r-g)*g**5/r**6
    V0=J/r**2-3*g/r**3
    V1=3/(x**9*g**2)*(d58*(24-7*J*x)
        +6*d9*(80*(J-6)*x**2+5*(230-19*J)*x-662)
        +sp.Rational(3,2)*d10*(160*(J-6)*x**2+(2300-183*J)*x-1348))
    U0=f*V0
    original_u1=s1*V0+f*V1
    a1=sp.factor(s1-f*w1/2)
    u1=sp.factor(original_u1-w1*U0+f*sp.diff(f*sp.diff(w1,r),r)/4)
    h=-g*(3*d58+10*d9+d10/2)
    return dict(r=r,g=g,J=J,d58=d58,d9=d9,d10=d10,f=f,dt=dt,dr=dr,s1=s1,
                w1=w1,V1=V1,U0=U0,original_u1=original_u1,a1=a1,u1=u1,h=h,
                shifted_a1=sp.factor(a1+h*sp.diff(f,r)),
                shifted_u1=sp.factor(u1+h*sp.diff(U0,r)))


def checks(e):
    r,g=e['r'],e['g']
    d58,d9,d10=(e[key] for key in ('d58','d9','d10'))
    only58={d58:1,d9:0,d10:0}
    q=3*g**6/r**5
    coordinate_speed=sp.factor(e['s1'].subs(only58)+e['f']*sp.diff(q,r)-q*sp.diff(e['f'],r))
    coordinate_potential=sp.factor(e['original_u1'].subs(only58)-q*sp.diff(e['U0'],r))
    identity={key:sp.factor(sp.diff(e[key],d10)-sp.diff(e[key],d9)/2+sp.Rational(3,2)*sp.diff(e[key],d58))
              for key in ('dt','dr','w1','V1','shifted_a1','shifted_u1')}
    horizon={key:sp.factor(e[key].subs(r,g)) for key in ('shifted_a1','shifted_u1','w1')}
    horizon.update({key:sp.factor((e[key]+e['h']*sp.diff(e['f'],r)).subs(r,g)) for key in ('dt','dr')})
    wrong=sp.factor(e['s1'].subs(only58)-e['f']*sp.diff(q,r)+q*sp.diff(e['f'],r))
    return {'d58_master_coordinate_change':str(q),
            'd58_speed_coordinate_residual':str(coordinate_speed),
            'd58_potential_coordinate_residual':str(coordinate_potential),
            'd10_minus_half_d9_plus_three_halves_d58_residuals':{k:str(v) for k,v in identity.items()},
            'shifted_horizon_residuals':{k:str(v) for k,v in horizon.items()},
            'wrong_coordinate_sign_residual':str(wrong),
            'passed':coordinate_speed==0 and coordinate_potential==0 and wrong!=0
                     and all(v==0 for v in identity.values()) and all(v==0 for v in horizon.values())}


def calculate():
    if digest(SOURCE.read_bytes())!=SOURCE_HASH:
        raise ValueError('Retained cubic primary source changed')
    e=expressions()
    result=checks(e)
    return {'status':'CUBIC_AXIAL_OPERATOR_AND_REDUNDANT_DIRECTION_CHECKED_NOT_QNM',
            'source':'https://arxiv.org/abs/2005.13923v3','source_pdf_sha256':SOURCE_HASH,
            'source_equations':['2.7-2.11','2.23-2.24','B.6'],
            'script_sha256':digest(Path(__file__).read_bytes()),'sympy_version':sp.__version__,
            'expressions':{key:str(sp.factor(e[key])) for key in
                           ('dt','dr','w1','V1','a1','u1','h','shifted_a1','shifted_u1')},
            'checks':result,'all_checks_pass':result['passed'],
            'physical_heavy_field_QNM_shift':None,
            'limitations':['Source epsilon and rg normalization, not quartic b1 or geometric mass M.',
                           'Master-equation coordinate equivalence does not assert equality of matter frames.',
                           'No eigenvalue solve or complete scalar-loop coefficient matching in this batch.',
                           'Known field-redefinition redundancy, not a discovery.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/cubic-axial-operator-control-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass']}))
    if not result['all_checks_pass']:
        raise AssertionError('Cubic operator controls failed; report retained')
