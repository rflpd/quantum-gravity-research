#!/usr/bin/env python3
"""Schwarzschild axial matching on a complex exterior contour, GR only."""

import json
from pathlib import Path
import time

import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.optimize import root

from geometry_bridge_benchmark import ROOT, digest


def outgoing_coefficients(omega, ell, order):
    J = ell*(ell+1)
    # t=1/r; a=1-2t. Coefficients of P F_tt + Q F_t - U F.
    P = {4:1,5:-4,6:4}
    Q = {2:-2j*omega,3:2+4j*omega,4:-10,5:12}
    V = {2:-J,3:2*J+6,4:-12}
    coefficients = [1+0j]
    for n in range(1,order+1):
        k = n+1
        known = sum((P.get(k-j+2,0)*j*(j-1)+Q.get(k-j+1,0)*j+V.get(k-j,0))*c
                    for j,c in enumerate(coefficients))
        coefficients.append(known/(2j*omega*n))
    return np.asarray(coefficients)


def boundary_logs(omega, ell, epsilon, outer, order):
    p = -2j*omega
    A, B, C = .5, -.25, (ell*(ell+1)-3)/8
    c1 = (C-A*B*p*(2*p+1))/(A*A*(2*p+1))
    inner_log = p/epsilon+c1/(1+c1*epsilon)
    coefficients = outgoing_coefficients(omega,ell,order)
    F = sum(c/outer**n for n,c in enumerate(coefficients))
    dF = sum(-n*c/outer**(n+1) for n,c in enumerate(coefficients))
    outer_log = 1j*omega/(1-2/outer)+dF/F
    return inner_log,outer_log


def mismatch(omega, settings, operator=None, boundary=None):
    ell, match = 2, settings['match']
    epsilon, length = settings['epsilon'], settings['length']
    direction = np.exp(1j*settings['angle'])
    outer = match+length*direction
    inner_log,outer_log = (boundary or boundary_logs)(omega,ell,epsilon,outer,settings['order'])

    def radial_rhs(r,state):
        if operator is None:
            f, fp = 1-2/r, 2/r**2
            U = f*(ell*(ell+1)/r**2-6/r**3)
        else:
            f, fp, U = operator(r)
        return np.array([state[1],-fp/f*state[1]-(omega**2-U)/f**2*state[0]])

    kw = dict(method='DOP853',rtol=settings['rtol'],atol=settings['rtol']*1e-3)
    inward = solve_ivp(lambda s,v:direction*radial_rhs(match+s*direction,v),
                       (length,0),[1+0j,outer_log],**kw)
    outward = solve_ivp(radial_rhs,(2+epsilon,match),[1+0j,inner_log],**kw)
    if not inward.success or not outward.success:
        raise RuntimeError('Radial integration failed')
    left,right = outward.y[:,-1],inward.y[:,-1]
    return left[1]/left[0]-right[1]/right[0]


def solve_case(settings, mismatch_function=mismatch):
    def equation(pair):
        value = mismatch_function(complex(*pair),settings)
        return [value.real,value.imag]
    started = time.monotonic()
    solved = root(equation,[.37,-.09],tol=1e-9)
    omega = complex(*solved.x)
    residual = abs(mismatch_function(omega,settings))
    return {'settings':settings,'omega':[omega.real,omega.imag],
            'root_success':bool(solved.success),'root_message':str(solved.message),
            'matching_residual':float(residual),'evaluations':int(solved.nfev),
            'elapsed_seconds':time.monotonic()-started}


def calculate():
    import qnm
    from qnm.schwarzschild.overtonesequence import SchwOvertoneSeq
    reference = SchwOvertoneSeq(s=-2,l=2,n_max=0,tol=1e-12)
    reference.find_sequence()
    target = complex(reference.omega[0])
    base = dict(match=3.,epsilon=1e-5,length=40.,angle=.7,order=12,rtol=1e-10)
    cases = [base,{**base,'length':60.,'order':16},
             {**base,'angle':.9,'order':16},
             {**base,'epsilon':3e-6,'match':4.,'length':60.,'order':16,'rtol':2e-11}]
    rows = []
    for case in cases:
        row = solve_case(case)
        row['absolute_reference_error'] = abs(complex(*row['omega'])-target)
        rows.append(row)
        print(json.dumps(row),flush=True)
    spread = max(abs(complex(*a['omega'])-complex(*b['omega'])) for a in rows for b in rows)
    # Frozen before running: a component benchmark, not precision for a tiny EFT shift.
    passed = all(row['root_success'] and row['matching_residual']<1e-7
                 and row['absolute_reference_error']<1e-6 for row in rows) and spread<1e-6
    return {'status':'GR_COMPLEX_CONTOUR_BENCHMARK_NOT_EFT_SHIFT',
            'qnm_version':qnm.__version__,'scipy_version':scipy.__version__,
            'reference_method':'fresh qnm Schwarzschild continued-fraction solve',
            'reference_omega':[target.real,target.imag],
            'script_sha256':digest(Path(__file__).read_bytes()),
            'cases':rows,'max_pairwise_frequency_difference':spread,
            'thresholds':{'reference_error':1e-6,'spread':1e-6,'matching_residual':1e-7},
            'all_checks_pass':passed,'physical_gravitational_QNM_shift':None,
            'limitations':['GR only; no nonzero quartic or cubic coupling.',
                           'Finite-boundary numerical checks are not certified error bounds.',
                           'Horizon series only through first correction; higher orders still needed.',
                           'Reference agreement does not validate a small coupling derivative.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/quartic-gr-global-control-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass']}))
    if not result['all_checks_pass']:
        raise AssertionError('GR benchmark failed; result retained')
