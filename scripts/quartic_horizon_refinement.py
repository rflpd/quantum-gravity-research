#!/usr/bin/env python3
"""Higher-order horizon seeds for the local quartic response benchmark."""

from functools import lru_cache
from math import comb
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import polynomial as poly

from geometry_bridge_benchmark import ROOT, digest
import quartic_gr_global_control as gr
import quartic_response_control as response
from quartic_sign_audit import load_matching


def inverse_radius_taylor(coefficients,order):
    return np.array([sum(c*((-1)**n*comb(k+n-1,n)/2**(k+n) if k else int(n==0))
                         for k,c in enumerate(coefficients)) for n in range(order+1)])


@lru_cache(maxsize=8)
def horizon_arrays(order):
    arrays,_=response.prepared_operator()
    return [inverse_radius_taylor(a,order+2) for a in arrays]


def horizon_coefficients(omega,b,order):
    if type(order) is not int or not 1<=order<=8:
        raise ValueError('Horizon order must be an integer from 1 to 8')
    a0,a1,u0,u1=horizon_arrays(order)
    a,u=a0+b*a1,u0+b*u1
    if abs(a[0])+abs(u[0])>1e-13:
        raise ValueError('Horizon Taylor constant failed')
    A=a[1]
    p=-1j*omega/A
    P=poly.polymul(a,a)
    Q=poly.polymul(a,poly.polyder(a))
    at=lambda array,k:array[k] if 0<=k<len(array) else 0
    coefficients=[1+0j]
    for n in range(1,order+1):
        known=sum((at(P,n-j+2)*(p+j)*(p+j-1)+at(Q,n-j+1)*(p+j)-at(u,n-j))*c
                  for j,c in enumerate(coefficients))
        denominator=A*A*n*(2*p+n)
        if abs(denominator)<1e-14:
            raise ValueError('Resonant Frobenius denominator')
        coefficients.append(-known/denominator)
    return p,np.array(coefficients)


def refined_mismatch(omega,settings):
    b=settings['coupling']
    _,(a1,da1,u1)=response.prepared_operator()

    def operator(r):
        f=1-2/r
        return f+b*a1(r),2/r**2+b*da1(r),f*(6/r**2-6/r**3)+b*u1(r)

    def boundary(omega,ell,epsilon,outer,order):
        p,c=horizon_coefficients(omega,b,settings['horizon_order'])
        inner=p/epsilon+poly.polyval(epsilon,poly.polyder(c))/poly.polyval(epsilon,c)
        c=response.outgoing(omega,order,b)
        F=sum(v/outer**n for n,v in enumerate(c))
        dF=sum(-n*v/outer**(n+1) for n,v in enumerate(c))
        return inner,1j*omega/operator(outer)[0]+dF/F

    return gr.mismatch(omega,settings,operator,boundary)


def calculate():
    load_matching()
    base=dict(match=3.,length=60.,angle=.7,order=16,rtol=2e-11)
    variants=[{**base,'epsilon':1e-2,'horizon_order':6},
              {**base,'epsilon':1e-3,'horizon_order':4},
              {**base,'epsilon':1e-4,'horizon_order':2}]
    rows=[]
    for index,settings in enumerate(variants):
        for step in (3e-4,1e-4):
            roots=[gr.solve_case({**settings,'coupling':sign*step},refined_mismatch) for sign in (-1,1)]
            value=(complex(*roots[1]['omega'])-complex(*roots[0]['omega']))/(2*step)
            row={'variant':index,'step':step,'roots':roots,'derivative':[value.real,value.imag]}
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='roots'}),flush=True)
    values=[complex(*row['derivative']) for row in rows]
    spread=max(abs(a-b) for a in values for b in values)
    reference=.3736716844180418-.0889623156889357j
    fractional=[[v.real/reference.real,v.imag/reference.imag] for v in values]
    passed=spread<2e-5 and all(root['root_success'] and root['matching_residual']<1e-7 for row in rows for root in row['roots'])
    return {'status':'HIGHER_HORIZON_ORDER_LOCAL_QUARTIC_CONTROL',
            'script_sha256':digest(Path(__file__).read_bytes()),
            'dependencies':{name:digest((ROOT/'scripts'/name).read_bytes()) for name in
                            ('quartic_response_control.py','quartic_gr_global_control.py','quartic_liouville_control.py')},
            'rows':rows,'derivative_spread':spread,'fractional_responses':fractional,
            'thresholds':{'derivative_spread':2e-5,'root_residual':1e-7},
            'published_printed_precision_match':all(abs(v[0]-.22)<=.005 and abs(v[1]+.64)<=.005 for v in fractional),
            'all_checks_pass':passed,'physical_heavy_field_QNM_shift':None,
            'limitations':['Same source equation, outgoing boundary series and integration library.',
                           'Numerical first-order coupling derivative, not a UV-matched heavy-field prediction.',
                           'Finite-coupling roots include unspecified higher-order completion.',
                           'No certified spectral error bound or discovery.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/quartic-horizon-refinement-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass'],'spread':result['derivative_spread']}))
    if not result['all_checks_pass']:
        raise AssertionError('Horizon refinement failed; report retained')
