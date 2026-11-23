#!/usr/bin/env python3
"""Static metric/electric reconstruction in a conditional local NLED model."""

from datetime import datetime, timezone
import fcntl
from fractions import Fraction
import json
import math
import multiprocessing as processes
import os
from pathlib import Path
import shutil
import signal
import time

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

import nled_boundary_response as boundary
from geometry_bridge_benchmark import ROOT, check_budget, digest

CONFIG = ROOT/'config/discovery_nled_static_v1.json'
CONTRACT = ROOT/'docs/nled_static_contract_20260918.md'
CONFIG_HASH = 'ad81e353b36ac22b52d8a97dc8a756b7ad6454e177ae4017bfe10ae4ed981eef'
CONTRACT_HASH = '9b1cc8376e605082557713f3dae5309550d3ffd7b6af9756f65d8efb5fc09650'
LEDGER = ROOT/'data/derived/nled-boundary-v1/boundary_20260918T210009657446Z.json'
OUTPUT = ROOT/'data/derived/nled-static-v1'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen static input changed')
    config = json.loads(CONFIG.read_text())
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    boundary.load_config()
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def matrices(r, p, eta, j2, high_precision=False):
    if j2 <= 2 or eta <= 0 or r <= 0 or min(p['A'], p['E'], p['f']) <= 0:
        raise ValueError('Require ell>=2, positive charge and exterior coefficients')
    sqrt = mp.sqrt if high_precision else math.sqrt
    matrix = mp.matrix if high_precision else np.array
    f, A, Ar, E = (p[key] for key in ('f', 'A', 'Ar', 'E'))
    k, qhat = j2-2, sqrt(2*eta)
    s = sqrt(k/2)
    t, C, root = qhat/s, 2*qhat*s, sqrt(A)
    fpp = -2*(1-f)/r**2+4*eta*A/r**4
    K = matrix([[f, 0, r, 0],
                [-t*f/r**2, f*Ar/(2*A*root), -t/r, 1/root],
                [(k+2*f)/r, C*root/r**2, 2, 0],
                [0, j2*root, 0, 0]])
    N = matrix([[0, 0, 1, 0], [0, 0, 0, 1/(r*r*E)],
                [(fpp+j2/r**2)/f, C*A/(r*r*f), 0, 0],
                [j2*A*t/(f*r*r), j2*A/f, 0, 0]])
    return K, N


def polynomial_coefficients(r, setting):
    eta, alpha, beta = (mp.mpf(setting[key]) for key in ('eta', 'alpha', 'beta'))
    f = lambda x: 1-(1+eta)/x+eta/x**2-alpha*eta**2/(5*x**6)
    A = lambda x: 1-2*alpha*eta/x**4
    return {'f': f(r), 'fp': mp.diff(f, r), 'A': A(r), 'Ar': mp.diff(A, r),
            'Arr': mp.diff(A, r, 2), 'E': 1+(4*beta-2*alpha)*eta/r**4,
            'Lbar': eta/r**4-alpha*eta**2/r**8}


def analytic_checks(c):
    rows = []
    with mp.workdps(c['dps']):
        J = mp.matrix([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]])
        for setting in c['analytic_settings']:
            eta = mp.mpf(setting['eta'])
            j2 = setting['ell']*(setting['ell']+1)
            weight = mp.mpf(j2)/(j2-2)
            Jp = mp.matrix([[0,0,weight,0],[0,0,0,1],[-weight,0,0,0],[0,-1,0,0]])
            for r in map(mp.mpf, c['analytic_radii']):
                def state_map(x, wrong=False):
                    p = polynomial_coefficients(x, setting)
                    K, _ = matrices(x, p, eta, j2, True)
                    if wrong:
                        K[1,0] = K[1,2] = 0
                    return K
                p = polynomial_coefficients(r, setting)
                f,A,Ar,Arr,fp,E,L = (p[key] for key in ('f','A','Ar','Arr','fp','E','Lbar'))
                V11 = (j2+3*(f-1))/r**2+L
                V12 = 2*mp.sqrt(eta*A*(j2-2))/r**3
                V22 = j2*A/(r*r*E)+4*eta*A/r**4-fp*Ar/(2*A)+f*(3*Ar*Ar/(4*A*A)-Arr/(2*A))
                M = mp.matrix([[0,0,1/f,0],[0,0,0,1/f],[V11,V12,0,0],[V12,V22,0,0]])
                K,N = matrices(r,p,eta,j2,True)
                errors = []
                for wrong in (False,True):
                    Q = state_map(r,wrong)
                    Qp = mp.matrix(4,4)
                    for i in range(4):
                        for j in range(4):
                            Qp[i,j] = mp.diff(lambda x:state_map(x,wrong)[i,j],r)
                    errors.append(float(max(abs(v) for v in Qp+Q*M-N*Q)))
                symplectic = float(max(abs(v) for v in K.T*Jp*K+j2*J))
                rows.append({'setting':setting,'r':str(r),'intertwining_error':errors[0],
                             'omitted_metric_in_potential_error':errors[1],'symplectic_error':symplectic,
                             'checks_pass':max(errors[0],symplectic)<c['analytic_tolerance']})
    return rows


def far_zone_checks(c):
    rows = []
    P = np.array([[Fraction(0),Fraction(0)],[Fraction(0),Fraction(1)]],dtype=object)
    I = np.eye(2,dtype=int)
    for root in map(Fraction,c['exact_sqrt_eta']):
        eta,mu = root*root,1+root*root
        D = np.array([[-3*mu,4*root],[4*root,Fraction(0)]],dtype=object)
        T = 3*mu*I+D
        a,b = T/4,Fraction(3,2)*P
        Clog = -Fraction(3,10)*(T@P+P@T)
        residual3 = -4*b+6*P
        residual4 = -T@b-5*Clog-6*P@a
        physical = np.diag([-1,-2])@Clog@np.diag([Fraction(1,4),Fraction(1,3)])
        encode = lambda mat:[[str(v) for v in row] for row in mat]
        rows.append({'eta':str(eta),'c':1,'b':encode(b),'master_log_difference':encode(Clog),
                     'physical_leading_log_difference':encode(physical),
                     'residual_r_minus3':encode(residual3),'residual_r_minus4':encode(residual4),
                     'checks_pass':bool(all(v==0 for v in residual3.flat) and all(v==0 for v in residual4.flat))})
    return rows


def boundary_map(state, r, model):
    X = state[:2]
    p = model.coefficients(r)
    derivative = np.stack((state[2],state[3]/(r*r*p['E'])))
    condition = float(np.linalg.cond(X))
    D = np.linalg.solve(X.T,derivative.T).T
    weights = np.diag([model.j2/(model.j2-2),r*r*p['E']])
    flux = weights@D
    symmetry = float(np.max(abs(flux-flux.T)))
    return {'R':r,'D':D.tolist(),'flux':flux.tolist(),'source_condition':condition,
            'flux_symmetry_absolute':symmetry,'flux_symmetry_scaled':symmetry/max(1.,float(np.max(abs(flux))))}


def discrepancy(a,b):
    a,b = np.asarray(a),np.asarray(b)
    absolute = float(np.max(abs(a-b)))
    return {'absolute':absolute,'scaled':absolute/max(1.,float(np.max(abs(a))),float(np.max(abs(b))))}


def physical_task(args):
    saved, chi, kind, parent, c, reference = args
    started = time.monotonic()
    profile = boundary.Profile(saved['nodes'],saved['values'])
    model = boundary.Model(profile,chi,parent,kind)
    runs = []
    for offset in parent['horizon_offsets']:
        master_run,master = boundary.solve_model(model,parent,offset,'fundamental')
        start = master_run['start']
        initial_master = master.sol(start).reshape(2,2,2)
        initial_master = np.vstack((initial_master[0],initial_master[1]))
        initial = matrices(start,model.coefficients(start),model.eta,model.j2)[0]@initial_master
        for method in ('DOP853','Radau'):
            def rhs(r,y):
                _,N = matrices(r,model.coefficients(r),model.eta,model.j2)
                return (N@y.reshape(4,2)).ravel()
            solution = solve_ivp(rhs,(start,max(parent['radii'])),initial.ravel(),method=method,
                                 rtol=c['ode_rtol'],atol=c['ode_atol'],max_step=.2,dense_output=True)
            if not solution.success:
                raise ArithmeticError(solution.message)
            rows = []
            for index,r in enumerate(parent['radii']):
                p = model.coefficients(r)
                K,_ = matrices(r,p,model.eta,model.j2)
                master_state = master.sol(r).reshape(2,2,2)
                master_state = np.vstack((master_state[0],master_state[1]))
                direct = boundary_map(solution.sol(r).reshape(4,2),r,model)
                mapped = boundary_map(K@master_state,r,model)
                oldY = np.array(reference['runs'][-2]['rows'][index]['Y'])
                old = boundary_map(K@np.vstack((np.eye(2),oldY)),r,model)
                rows.append({'R':r,'physical':direct,'master_reconstructed':mapped,
                             'direct_master':discrepancy(direct['D'],mapped['D']),
                             'direct_saved_master':discrepancy(direct['D'],old['D']),
                             'flux_direct_master':discrepancy(direct['flux'],mapped['flux'])})
            runs.append({'offset':offset,'method':method,'nfev':solution.nfev,'rows':rows})
    comparisons = []
    for index,r in enumerate(parent['radii']):
        reference_row = runs[-1]['rows'][index]['physical']
        spread = max(discrepancy(run['rows'][index]['physical']['D'],reference_row['D'])['scaled'] for run in runs)
        comparisons.append({'R':r,'solver_offset_spread_scaled':spread})
    worst = max([row[key]['scaled'] for run in runs for row in run['rows']
                 for key in ('direct_master','direct_saved_master','flux_direct_master')]
                +[row['physical']['flux_symmetry_scaled'] for run in runs for row in run['rows']]
                +[row['solver_offset_spread_scaled'] for row in comparisons])
    condition = max(row['physical']['source_condition'] for run in runs for row in run['rows'])
    return {'chi_h':chi,'kind':kind,'horizon':model.rh,'runs':runs,'comparisons':comparisons,
            'maximum_scaled_discrepancy':worst,'max_source_condition':condition,
            'checks_pass':bool(worst<c['scaled_response_tolerance'] and condition<c['condition_max']),
            'pid':os.getpid(),'elapsed_seconds':time.monotonic()-started}


def calculate(config):
    c = config['calculation']
    parent = boundary.load_config()['calculation']
    ledger = json.loads(LEDGER.read_text())['result']
    profile = ledger['coefficient_profiles'][-1]
    analytic,far = analytic_checks(c),far_zone_checks(c)
    tasks = []
    for chi in parent['chi_h']:
        reference = next(row for row in ledger['responses'] if row['chi_h']==chi and row['profile_size']==513)
        for kind in ('full','S_only'):
            tasks.append((profile,chi,kind,parent,c,reference['models'][kind]))
    for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
        os.environ[key] = '1'
    with processes.get_context('spawn').Pool(config['resources']['workers']) as pool:
        physical = pool.map(physical_task,tasks)
    timings = [{key:row.pop(key) for key in ('pid','elapsed_seconds')} for row in physical]
    contrasts = []
    for chi in parent['chi_h']:
        full,restricted = [next(row for row in physical if row['chi_h']==chi and row['kind']==kind) for kind in ('full','S_only')]
        for index,r in enumerate(parent['radii']):
            F,S = [np.array(row['runs'][-1]['rows'][index]['physical']['D']) for row in (full,restricted)]
            contrasts.append({'chi_h':chi,'R':r,'R_delta_D':(r*(F-S)).tolist(),
                              'interpretation':'Fixed H,B field-gradient contrast, not a Love constant or EFT error-controlled prediction'})
    negative = max(row['omitted_metric_in_potential_error'] for row in analytic)>c['negative_control_floor']
    passed = all(row['checks_pass'] for row in analytic+far+physical) and negative
    return {'analytic_checks':analytic,'far_zone_checks':far,'physical_runs':physical,'contrasts':contrasts,
            'negative_control_detected':negative,'all_calculation_checks_pass':passed,
            'static_field_reconstruction_checked':True,'physical_boundary_action_normalization':None,
            'finite_asymptotic_Love_matrix':None,'full_EFT_remainder_bound':None,'lifetime':None,
            'observational_sensitivity':None,'novelty_claim':False},timings


def deadline(signum,frame):
    raise TimeoutError('Frozen static reconstruction budget exceeded')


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
            report['status'] = 'CONDITIONAL_STATIC_FIELD_MAP_CHECKED' if report['result']['all_calculation_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED',error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM,previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(report,indent=2,allow_nan=False)+'\n'
        if len(payload.encode())>config['resources']['derived_bytes_max']:
            raise ValueError('Derived size ceiling exceeded')
        path = OUTPUT/f'static_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path':str(path.relative_to(ROOT)),'sha256':digest(path.read_bytes()),
                          'status':report['status'],'elapsed_seconds':report['elapsed_seconds'],'error':report.get('error')},indent=2))
        if report['status']!='CONDITIONAL_STATIC_FIELD_MAP_CHECKED':
            raise SystemExit(1)


if __name__=='__main__':
    main()
