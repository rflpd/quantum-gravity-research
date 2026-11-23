#!/usr/bin/env python3
"""Complete ell2 quartic-NLED logarithm with exact source normalization."""

from datetime import datetime, timezone
import fcntl
from fractions import Fraction as F
import json
import multiprocessing as processes
import os
from pathlib import Path
import shutil
import signal
import time

import mpmath as mp
import numpy as np

import nled_static_response as static
from geometry_bridge_benchmark import ROOT, check_budget, digest

CONFIG = ROOT/'config/discovery_nled_log_v1.json'
CONTRACT = ROOT/'docs/nled_log_contract_20260918.md'
CONFIG_HASH = '6ecbd646ef80c376a9993b4bf30129e254d4ec8e507bbf6be84ee8cf0f9fdca2'
CONTRACT_HASH = 'c797094255667d8c5d3d803ec47931c3afcc5c4c02cee397984bbb2b72c62e2e'
OUTPUT = ROOT/'data/derived/nled-log-v1'


def load_config():
    for path, expected in ((CONFIG,CONFIG_HASH),(CONTRACT,CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen logarithm input changed')
    config = json.loads(CONFIG.read_text())
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {path}')
    static.load_config()
    check_budget(config,shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def exact_matrix(rows):
    return np.array([[F(v) for v in row] for row in rows],dtype=object)


def pack(matrix):
    return [[str(v) for v in row] for row in matrix]


def number(value):
    value = F(value)
    return mp.mpf(value.numerator)/value.denominator


def parameters(root,a,b):
    root,a,b = F(root),F(a),F(b)
    if not 0 < root <= 1 or min(a,b) < 0:
        raise ValueError('Require 0<sqrt(eta)<=1 and nonnegative quartic couplings')
    return root,a,b


def complete_log(root,a,b):
    root,a,b = parameters(root,a,b)
    mixed = F(24,5)*root*(a-b)
    return exact_matrix([[0,mixed],[mixed,F(18,5)*(1+root*root)*(3*a-2*b)]])


def variation_coefficients(root,a,b):
    root,a,b = parameters(root,a,b)
    eta,mu = root*root,1+root*root
    return {6:exact_matrix([[0,0],[0,20*a-24*b]]),
            7:exact_matrix([[0,-4*root*a],[-4*root*a,-24*mu*a]]),
            8:exact_matrix([[-F(8,5)*a*eta,0],[0,20*a*eta]])}


def full_potential(x,eta,a,b,expanded=False):
    f = 1-(1+eta)*x+eta*x*x-a*eta*x**6/5
    fp = (1+eta)*x*x-2*eta*x**3+6*a*eta*x**7/5
    A,Ar,Arr = 1-2*a*x**4,8*a*x**5,-40*a*x**6
    E,L = 1+(4*b-2*a)*x**4,eta*x**4-a*eta*x**8
    v11 = (6+3*(f-1))*x*x+L
    v12 = 4*mp.sqrt(eta*A)*x**3
    if expanded:
        Q2,Lff,LGG = 2*eta,-2*a/eta,-2*b/eta
        v22 = 6*x*x/(1-Q2*LGG*x**4/A)+2*Q2*A*x**4
        v22 -= (L+(6*f-1)*x*x)*Q2*Lff*x**4/A
        v22 += 3*f*Q2**2*Lff**2*x**10/(A*A)
    else:
        v22 = 6*A*x*x/E+4*eta*A*x**4-fp*Ar/(2*A)+f*(3*Ar*Ar/(4*A*A)-Arr/(2*A))
    return mp.matrix([[v11,v12],[v12,v22]])


def exact_routes(root,a,b):
    root,a,b = parameters(root,a,b)
    eta,mu = root*root,1+root*root
    I = exact_matrix([[1,0],[0,1]])
    T = exact_matrix([[0,4*root],[4*root,3*mu]])
    dV = variation_coefficients(root,a,b)
    first = -dV[6]/4
    recurrence = (-T@first+dV[6]@T/4-dV[7])/5
    residual3 = -4*first-dV[6]
    residual4 = -T@first-5*recurrence+dV[6]@T/4-dV[7]
    P = {0:I,1:-T/4,3:eta*T/4,4:-eta*eta*I}
    Q = {0:3*I,1:-T/2,4:eta*eta*I}
    density,kinetic = {},{}
    for i,Pi in P.items():
        for j,Pj in P.items():
            for n,Vn in dV.items():
                degree = i+j+n
                density[degree] = density.get(degree,0)+Pi.T@Vn@Pj
    for i,Qi in Q.items():
        for j,Qj in Q.items():
            degree = i+j+8
            term = -a*eta/5*(Qi.T@Qj)
            kinetic[degree] = kinetic.get(degree,0)+term
            density[degree] = density.get(degree,0)+term
    integral_log = -density[7]/5
    candidate = complete_log(root,a,b)
    checks = all(v==0 for v in residual3.flat) and all(v==0 for v in residual4.flat)
    checks &= np.array_equal(recurrence,candidate) and np.array_equal(integral_log,candidate)
    return {'candidate':candidate,'recurrence':recurrence,'integral_log':integral_log,
            'density':density,'kinetic_density':kinetic,'first':first,'checks_pass':bool(checks)}


def numerical_checks(root,a,b,c,integrate=False):
    variation = variation_coefficients(root,a,b)
    exact = exact_routes(root,a,b)
    with mp.workdps(c['dps']):
        eta,am,bm = number(F(root)**2),number(a),number(b)
        coefficient_error = mp.mpf(0)
        for expanded in (False,True):
            for n in (6,7,8):
                for i,j in ((0,0),(0,1),(1,1)):
                    measured = mp.diff(lambda x:full_potential(x,eta,am,bm,expanded)[i,j],mp.mpf(0),n)/mp.factorial(n)
                    coefficient_error = max(coefficient_error,abs(measured-number(variation[n][i,j])))
        derivative_error = mp.mpf(0)
        for x in map(number,c['finite_x']):
            for i,j in ((0,0),(0,1),(1,1)):
                measured = mp.diff(lambda eps:full_potential(x,eta,eps*am,eps*bm)[i,j],mp.mpf(0))
                expected = sum(number(Vn[i,j])*x**n for n,Vn in variation.items())
                derivative_error = max(derivative_error,abs(measured-expected))
        integral_error,integral_value = None,None
        if integrate:
            lo,hi = map(number,c['integral_interval'])
            T = mp.matrix([[0,4*number(root)],[4*number(root),3*(1+eta)]])
            I = mp.eye(2)
            def direct(r):
                psi = r**3*I-r*r*T/4+eta*T/4-eta*eta/r*I
                first = 3*r*r*I-r*T/2+eta*eta/(r*r)*I
                dV = mp.matrix(2,2)
                for i in range(2):
                    for j in range(2):
                        dV[i,j] = mp.diff(lambda eps:full_potential(1/r,eta,eps*am,eps*bm)[i,j],mp.mpf(0))
                return psi.T*dV*psi-am*eta/(5*r**6)*(first.T*first)
            measured,closed = mp.matrix(2,2),mp.matrix(2,2)
            for i in range(2):
                for j in range(2):
                    measured[i,j] = mp.quad(lambda r:direct(r)[i,j],[lo,hi])
                    closed[i,j] = sum(number(coef[i,j])*(mp.log(hi/lo) if n==7 else
                                      (hi**(7-n)-lo**(7-n))/(7-n)) for n,coef in exact['density'].items())
            integral_error = max(abs(v) for v in measured-closed)
            integral_value = [[mp.nstr(measured[i,j],50) for j in range(2)] for i in range(2)]
        maximum = max(coefficient_error,derivative_error,integral_error or 0)
        return {'Taylor_coefficient_error':float(coefficient_error),'finite_amplitude_derivative_error':float(derivative_error),
                'Green_integral_error':None if integral_error is None else float(integral_error),
                'Green_integral':integral_value,'checks_pass':bool(maximum<c['numerical_tolerance'])}


def source_comparison(root,setting):
    root = F(root)
    radius,kappa,e,c2 = (F(setting[key]) for key in ('Rplus','kappa','e','c2'))
    if min(radius,kappa,e,c2) <= 0:
        raise ValueError('Require positive source normalization parameters')
    qbar = radius*root/kappa
    Q2,M = 2*qbar*qbar,(1+root*root)*radius/(kappa*kappa)
    a = 8*e**4*c2*Q2/radius**4
    sign = exact_matrix([[1,0],[0,-1]])
    converted = -sign@complete_log(root,a,0)@sign
    prefactor = kappa*e**4*Q2*c2/(5*radius**5)
    published = prefactor*exact_matrix([[0,192*qbar],[192*qbar,-432*kappa*M]])
    extremal = None
    if root==1:
        electric = sign@converted@sign
        appendix = -e**4*c2/(5*kappa*kappa*radius*radius)*exact_matrix([[0,384],[384,1728]])
        extremal = {'electric_converted':pack(electric),'appendix_E10':pack(appendix),
                    'checks_pass':np.array_equal(electric,appendix)}
    return {'normalization':setting,'a':str(a),'converted_magnetic_beta':pack(converted),
            'published_Eq5_13_magnetic_beta':pack(published),'extremal_appendix':extremal,
            'checks_pass':bool(np.array_equal(converted,published) and (extremal is None or extremal['checks_pass']))}


def charge_task(args):
    root,c = args
    started = time.monotonic()
    rows = []
    for coupling in c['couplings']:
        a,b = F(coupling['a']),F(coupling['b'])
        exact = exact_routes(root,a,b)
        numeric = numerical_checks(root,a,b,c,coupling['name'] in c['integral_names'])
        T = exact_matrix([[0,4*F(root)],[4*F(root),3*(1+F(root)**2)]])
        Pa = exact_matrix([[0,0],[0,1]])
        missing = -F(3,10)*(4*b)*(T@Pa+Pa@T)
        contrast = exact['candidate']-complete_log(root,a,0)
        rows.append({'coupling':coupling,'complete_log':pack(exact['candidate']),
                     'from_recurrence':pack(exact['recurrence']),'from_Green_residue':pack(exact['integral_log']),
                     'r_minus1_solution_coefficient':pack(exact['first']),
                     'Green_density_x_powers':{str(n):pack(v) for n,v in sorted(exact['density'].items())},
                     'kinetic_density_minimum_x_power':min(exact['kinetic_density']),
                     'missing_invariant_identity_pass':np.array_equal(contrast,missing),
                     'numerical_checks':numeric,
                     'checks_pass':bool(exact['checks_pass'] and numeric['checks_pass'] and np.array_equal(contrast,missing))})
    source = [source_comparison(root,setting) for setting in c['source_normalizations']]
    restricted = complete_log(root,F(1,100),0)
    dirac = complete_log(root,F(1,100),F(7,400))
    ratios = {'mixed':str(dirac[0,1]/restricted[0,1]),'electric':str(dirac[1,1]/restricted[1,1]),'gravitational':None}
    passed = all(row['checks_pass'] for row in rows+source) and ratios['mixed']=='-3/4' and ratios['electric']=='-1/6'
    return {'sqrt_eta':root,'eta':str(F(root)**2),'rows':rows,'source_comparisons':source,
            'Dirac_over_S_only_ratios':ratios,'checks_pass':passed,
            'pid':os.getpid(),'elapsed_seconds':time.monotonic()-started}


def calculate(config):
    c = config['calculation']
    for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        os.environ[key] = '1'
    with processes.get_context('spawn').Pool(min(config['resources']['workers'],len(c['sqrt_eta']))) as pool:
        rows = pool.map(charge_task,[(root,c) for root in c['sqrt_eta']])
    timings = [{key:row.pop(key) for key in ('pid','elapsed_seconds')} for row in rows]
    passed = all(row['checks_pass'] for row in rows)
    return {'charge_cases':rows,'all_calculation_checks_pass':passed,
            'complete_quartic_NLED_ell2_log_matrix_checked':passed,
            'finite_asymptotic_Love_matrix':None,'physical_worldline_normalization':None,
            'full_EFT_remainder_bound':None,'lifetime':None,'observational_sensitivity':None,
            'novelty_claim':False},timings


def deadline(signum,frame):
    raise TimeoutError('Frozen complete-log budget exceeded')


def main():
    config = load_config()
    OUTPUT.mkdir(parents=True,exist_ok=True)
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        created,started = datetime.now(timezone.utc),time.monotonic()
        report = {'created_utc':created.isoformat(),'config_sha256':CONFIG_HASH,'contract_sha256':CONTRACT_HASH,
                  'script_sha256':digest(Path(__file__).read_bytes()),'dependencies':config['dependencies'],
                  'new_retained_acquisition_bytes':0}
        previous = signal.signal(signal.SIGALRM,deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'],report['worker_timings'] = calculate(config)
            report['status'] = 'COMPLETE_QUARTIC_NLED_LOG_CHECKED' if report['result']['all_calculation_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED',error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM,previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(report,indent=2,allow_nan=False)+'\n'
        if len(payload.encode())>config['resources']['derived_bytes_max']:
            raise ValueError('Derived size ceiling exceeded')
        path = OUTPUT/f'log_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path':str(path.relative_to(ROOT)),'sha256':digest(path.read_bytes()),'status':report['status'],
                          'elapsed_seconds':report['elapsed_seconds'],'error':report.get('error')},indent=2))
        if report['status']!='COMPLETE_QUARTIC_NLED_LOG_CHECKED':
            raise SystemExit(1)


if __name__=='__main__':
    main()
