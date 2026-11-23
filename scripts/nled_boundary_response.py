#!/usr/bin/env python3
"""Coupled finite-boundary response in the local one-loop Dirac NLED model."""

from datetime import datetime, timezone
import fcntl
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
from scipy.integrate import quad_vec, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import digamma

from geometry_bridge_benchmark import ROOT, check_budget, digest
import constitutive_response as constitutive
import strong_field_background as background

CONFIG = ROOT/'config/discovery_nled_boundary_v1.json'
CONTRACT = ROOT/'docs/nled_boundary_contract_20260918.md'
CONFIG_HASH = '6b8d912b6cbd790e5b1327716c2c71157711e34568c355146a7e0c18bd579b55'
CONTRACT_HASH = '8b6f8f31f2eab0cdcbb720488d543018b8a1a762986da4f2c2fb73ca1a1dbe21'
OUTPUT = ROOT/'data/derived/nled-boundary-v1'
SERIES = tuple(float(-2**(2*n)*mp.bernoulli(2*n)/mp.factorial(2*n)) for n in range(2, 20))


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen boundary-response input changed')
    config = json.loads(CONFIG.read_text())
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {path}')
    constitutive.load_config()
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def kernels(z):
    if z < 0 or not math.isfinite(z):
        raise ValueError('Require finite nonnegative kernel argument')
    if z < .5:
        answer = np.zeros(4)
        for n, coef in enumerate(SERIES, 1):
            v = coef*z**(2*n)
            answer += v*np.array([1, 2+2*n, (2+2*n)*2*n, (2+2*n)*(2*n)**2])
        return answer
    exp = math.exp(-2*z)
    coth, csch2 = (1+exp)/(1-exp), 4*exp/(1-exp)**2
    return np.array([1/3-coth/z+1/z**2, 2/3-coth/z+csch2,
        csch2+coth/z-2*z*csch2*coth,
        -4*z*csch2*coth-csch2-coth/z+4*z*z*csch2*coth*coth+2*z*z*csch2*csch2])


def field_values(chi):
    chi = background.positive(chi)
    splits = sorted({-40., 0., math.log(80.), *([-math.log(chi)] if -40 < -math.log(chi) < math.log(80.) else [])})
    value = np.zeros(4)
    for lo, hi in zip(splits[:-1], splits[1:]):
        integral, error, info = quad_vec(lambda v: math.exp(-math.exp(v))*kernels(chi*math.exp(v)),
                                        lo, hi, epsabs=1e-26, epsrel=3e-12, full_output=True)
        if not info.success:
            raise ArithmeticError(f'Field quadrature failed: {info.message}')
        value += integral
    return value


def field_task(chi):
    started = time.monotonic()
    return {'chi': chi, 'values': field_values(chi).tolist(), 'pid': os.getpid(),
            'elapsed_seconds': time.monotonic()-started}


def J_double(chi):
    chi = background.positive(chi)
    if chi < .001:
        return chi**2/3-2*chi**4/15+16*chi**6/63-16*chi**8/15
    a = 1/(2*chi)
    return math.log(a)-float(digamma(a))-chi


class Profile:
    def __init__(self, nodes, values):
        self.nodes, self.values = np.asarray(nodes), np.asarray(values)
        self.log_nodes = np.log(self.nodes)
        self.spline = CubicSpline(self.log_nodes, self.values, axis=0, extrapolate=False)
        result = solve_ivp(lambda t, y: [(3*float(self.spline(t)[0])-y[0])/2],
                           (self.log_nodes[0], self.log_nodes[-1]), [self.nodes[0]**2/75],
                           method='DOP853', rtol=1e-11, atol=1e-28, max_step=.02,
                           t_eval=self.log_nodes)
        if not result.success:
            raise ArithmeticError(result.message)
        self.F_values = result.y[0]
        self.F_spline = CubicSpline(self.log_nodes, self.F_values, extrapolate=False)

    def at(self, chi):
        chi = background.positive(chi)
        if chi < self.nodes[0]*(1-1e-14) or chi > self.nodes[-1]*(1+1e-14):
            raise ValueError('Coefficient profile extrapolation forbidden')
        t = np.clip(math.log(chi), self.log_nodes[0], self.log_nodes[-1])
        H, M, DM, D2M = self.spline(t)
        return dict(H=float(H), M=float(M), DM=float(DM), D2M=float(D2M),
                    F=float(self.F_spline(t)), J=J_double(chi))

    def pack(self):
        return {'nodes': self.nodes.tolist(), 'values': self.values.tolist()}


class Model:
    def __init__(self, profile, chi_h, c, kind='full'):
        if kind not in ('full', 'S_only', 'RN'):
            raise ValueError('Unknown model')
        self.profile, self.chi_h, self.kind = profile, chi_h, kind
        self.eta, self.mu, self.j2 = c['eta'], 1+c['eta'], c['ell']*(c['ell']+1)
        if not 0 < self.eta < 1 or type(c['ell']) is not int or c['ell'] < 2:
            raise ValueError('Pilot requires nonextremal charge and integer ell>=2')
        self.lam = 0 if kind == 'RN' else background.positive(c['g'])**2/(12*math.pi**2)
        self.rh = 1. if kind == 'RN' else brentq(lambda r: self.coefficients(r)['f'], 1, 1.1, xtol=1e-14)

    def coefficients(self, r):
        r = background.positive(r)
        field = dict.fromkeys(('H', 'M', 'DM', 'D2M', 'F', 'J'), 0.) if not self.lam else self.profile.at(self.chi_h/r**2)
        h, m, dm, d2m, radial, J = (field[key] for key in ('H','M','DM','D2M','F','J'))
        lam, eta = self.lam, self.eta
        f = 1-self.mu/r+eta*(1-lam*radial)/r**2
        Lbar = eta*(1-3*lam*h)/r**4
        fp = (1-f)/r-r*Lbar
        A, Ar, Arr = 1-1.5*lam*m, 3*lam*dm/r, -3*lam*(dm+2*d2m)/r**2
        E = A if self.kind == 'S_only' else 1+lam*J
        if min(A, E) <= 0:
            raise ValueError('Nonpositive constitutive coefficient; pilot invalid')
        return {'r': r, 'f': f, 'fp': fp, 'Lbar': Lbar, 'A': A, 'Ar': Ar,
                'Arr': Arr, 'E': E, 'missing': lam*(J+1.5*m)}

    def potential(self, r, expanded=False):
        p = self.coefficients(r)
        f, fp, A, Ar, Arr, E, L = (p[key] for key in ('f','fp','A','Ar','Arr','E','Lbar'))
        v11 = (self.j2+3*(f-1))/r**2+L
        v12 = 2*math.sqrt(self.eta*A*(self.j2-2))/r**3
        if expanded:
            Fcal, Q2 = self.eta/r**4, 2*self.eta
            Lff = -r*Ar/(4*Fcal)
            Lfff = (r*r*Arr-20*Fcal*Lff)/(16*Fcal*Fcal)
            LGG = (A-E)/(2*Fcal)
            v22 = self.j2/r**2/(1-Q2*LGG/(r**4*A))+2*Q2*A/r**4
            v22 -= (L+(6*f-1)/r**2)*Q2*Lff/(r**4*A)
            v22 += 3*f*Q2**2*Lff**2/(r**10*A*A)-2*f*Q2**2*Lfff/(r**10*A)
        else:
            v22 = self.j2*A/(r*r*E)+4*self.eta*A/r**4
            v22 += -fp*Ar/(2*A)+f*(3*Ar*Ar/(4*A*A)-Arr/(2*A))
        return np.array([[v11, v12], [v12, v22]])


def rn_response(r, c):
    eta, mu = c['eta'], 1+c['eta']
    if c['ell'] != 2:
        raise ValueError('Closed regular solution implemented only for ell2')
    D = np.array([[-3*mu, 4*math.sqrt(eta)], [4*math.sqrt(eta), 0.]])
    d, O = np.linalg.eigh(D)
    a = (3*mu+d)/4
    psi = r**3-a*r*r+eta*a-eta*eta/r
    first = 3*r*r-2*a*r+eta*eta/(r*r)
    f = (1-1/r)*(1-eta/r)
    return f*O@np.diag(first/psi)@O.T


def solve_model(model, c, offset, method):
    delta = model.rh*offset
    start, end = model.rh+delta, max(c['radii'])
    Vh, fp = model.potential(model.rh), model.coefficients(model.rh)['fp']
    if fp <= 0 or start >= min(c['radii']):
        raise ValueError('Require simple outer horizon before boundaries')
    if method == 'fundamental':
        initial = np.concatenate(((np.eye(2)+Vh*delta/fp).ravel(), (Vh*delta).ravel()))
        def rhs(r, state):
            psi, z = state[:4].reshape(2,2), state[4:].reshape(2,2)
            return np.concatenate((z.ravel()/model.coefficients(r)['f'], (model.potential(r)@psi).ravel()))
        solver = 'DOP853'
    elif method == 'riccati':
        initial = (Vh*delta).ravel()
        def rhs(r, state):
            Y = state.reshape(2,2)
            return (model.potential(r)-Y@Y/model.coefficients(r)['f']).ravel()
        solver = 'Radau'
    else:
        raise ValueError('Unknown solver formulation')
    sol = solve_ivp(rhs, (start, end), initial, method=solver, dense_output=True,
                    rtol=c['ode_rtol'], atol=c['ode_atol'], max_step=.2)
    if not sol.success:
        raise ArithmeticError(sol.message)
    answers = []
    for r in c['radii']:
        state = sol.sol(r)
        if method == 'fundamental':
            psi, z = state[:4].reshape(2,2), state[4:].reshape(2,2)
            Y = np.linalg.solve(psi.T, z.T).T
            wronskian = float(np.max(np.abs(psi.T@z-z.T@psi))/max(1., np.linalg.norm(psi)*np.linalg.norm(z)))
            condition = float(np.linalg.cond(psi))
        else:
            Y = state.reshape(2,2)
            wronskian, condition = None, None
        answers.append({'R': r, 'Y': Y.tolist(), 'R_Y': (r*Y).tolist(),
                        'symmetry_error': float(np.max(np.abs(Y-Y.T))),
                        'normalized_Wronskian_error': wronskian, 'fundamental_condition': condition})
    return {'method': method, 'offset': offset, 'start': start, 'nfev': sol.nfev, 'rows': answers}, sol


def green_check(full, sol_full, sol_S, c, start):
    rows = []
    for R in c['radii']:
        def matrices(sol, r):
            state = sol.sol(r)
            return state[:4].reshape(2,2), state[4:].reshape(2,2)
        pF, zF = matrices(sol_full, R)
        pS, zS = matrices(sol_S, R)
        iF, iS = np.linalg.inv(pF), np.linalg.inv(pS)
        boundary_difference = zF@iF-(zS@iS).T
        startF, startZF = matrices(sol_full, start)
        startS, startZS = matrices(sol_S, start)
        initial_W = (startS@iS).T@(startZF@iF)-(startZS@iS).T@(startF@iF)
        estimates = []
        for order in c['green_orders']:
            nodes, weights = np.polynomial.legendre.leggauss(order)
            integral = np.zeros((2,2))
            for node, weight in zip(nodes, weights):
                r = (R+start)/2+(R-start)*node/2
                coef = full.coefficients(r)
                dV = np.diag([0., -full.j2*coef['missing']/(r*r*coef['E'])])
                UF, US = matrices(sol_full, r)[0]@iF, matrices(sol_S, r)[0]@iS
                integral += weight*(US.T@dV@UF)*(R-start)/2
            estimates.append({'order': order, 'integral': integral.tolist(), 'total': (initial_W+integral).tolist()})
        reference = np.array(estimates[-1]['total'])
        error = float(np.max(np.abs(boundary_difference-reference)))
        convergence = float(np.max(np.abs(reference-estimates[-2]['total'])))
        tolerance = c['green_absolute_tolerance']+c['green_relative_tolerance']*float(np.max(np.abs(reference)))
        rows.append({'R': R, 'direct_difference': boundary_difference.tolist(), 'initial_boundary_W': initial_W.tolist(),
                     'quadratures': estimates, 'identity_error': error, 'quadrature_change': convergence,
                     'tolerance': tolerance, 'checks_pass': max(error, convergence) < tolerance})
    return rows


def response_task(args):
    packed, chi, c = args
    started = time.monotonic()
    profile = Profile(**packed)
    kinds = ['RN'] if chi is None else ['full','S_only']
    result, solutions = {}, {}
    for kind in kinds:
        model = Model(profile, chi, c, kind)
        runs = []
        for offset in c['horizon_offsets']:
            for method in ('fundamental','riccati'):
                run, sol = solve_model(model, c, offset, method)
                runs.append(run)
                if offset == c['horizon_offsets'][-1] and method == 'fundamental':
                    solutions[kind] = sol
        comparisons = []
        for k, R in enumerate(c['radii']):
            Ys = [np.array(run['rows'][k]['Y']) for run in runs]
            spread = max(float(np.max(np.abs(Y-Ys[-2]))) for Y in Ys)
            exact_error = None if kind != 'RN' else float(np.max(np.abs(Ys[-2]-rn_response(R,c))))
            tolerance = c['response_absolute_tolerance']+c['response_relative_tolerance']*float(np.max(np.abs(Ys[-2])))
            comparisons.append({'R':R, 'solver_offset_spread':spread, 'RN_exact_error':exact_error,
                                'tolerance':tolerance, 'checks_pass':max(spread, exact_error or 0) < tolerance})
        points = np.geomspace(model.rh*(1+c['horizon_offsets'][-1]), max(c['radii']), 193)
        identity = max(float(np.max(np.abs(model.potential(r)-model.potential(r, True)))) for r in points)
        diagnostics = {'min_A':min(model.coefficients(r)['A'] for r in points),
                       'min_E':min(model.coefficients(r)['E'] for r in points),
                       'min_potential_eigenvalue':min(float(np.linalg.eigvalsh(model.potential(r))[0]) for r in points)}
        result[kind] = {'horizon':model.rh, 'horizon_residual':model.coefficients(model.rh)['f'],
                        'runs':runs, 'comparisons':comparisons, 'matrix_identity_error':identity,
                        'sampled_diagnostics_not_proof':diagnostics}
    greens = [] if chi is None else green_check(Model(profile,chi,c,'full'), solutions['full'], solutions['S_only'],
                                               c, result['full']['runs'][-2]['start'])
    passed = all(row['checks_pass'] for item in result.values() for row in item['comparisons'])
    passed &= all(item['matrix_identity_error'] < c['matrix_identity_tolerance'] for item in result.values())
    passed &= all(row['checks_pass'] for row in greens)
    return {'chi_h':chi, 'profile_size':len(packed['nodes']), 'models':result, 'green_identity':greens,
            'checks_pass':bool(passed), 'pid':os.getpid(), 'elapsed_seconds':time.monotonic()-started}


def action_reduction_check():
    with mp.workdps(45):
        A = lambda r: 1+mp.mpf('.03')/r**4
        E = lambda r: 1+mp.mpf('.04')/r**4
        f = lambda r: 1-mp.mpf('.6')/r
        psi = lambda r: r*r+mp.sin(r)
        Pi = lambda r: mp.sqrt(A(r))*psi(r)
        S = lambda r: 1/mp.sqrt(A(r))
        rows = []
        for r in map(mp.mpf, ('1.2','2','5')):
            from_constraints = A(r)*f(r)*mp.diff(lambda t:f(t)*mp.diff(Pi,t)/A(t),r)-6*A(r)*f(r)*Pi(r)/(r*r*E(r))
            potential = 6*f(r)*A(r)/(r*r*E(r))+f(r)*mp.diff(lambda t:f(t)*mp.diff(S,t),r)/S(r)
            canonical = f(r)*mp.diff(lambda t:f(t)*mp.diff(psi,t),r)-potential*psi(r)
            rows.append(float(abs(from_constraints/mp.sqrt(A(r))-canonical)))
        return max(rows)


def control_checks(profiles, c):
    rows = []
    with mp.workdps(c['dps']):
        for chi_float in c['field_controls']:
            chi = mp.mpf(str(chi_float))
            H = constitutive.field_integral(chi,'H')
            Mfun = lambda x: constitutive.field_integral(x,'two_H_plus_chi_Hprime')
            M, dM, d2M = Mfun(chi), mp.diff(Mfun,chi), mp.diff(Mfun,chi,2)
            ref = np.array(list(map(float,(H,M,chi*dM,chi*dM+chi*chi*d2M))))
            direct = field_values(chi_float)
            field_error = float(np.max(np.abs(direct-ref)/np.maximum(abs(ref),1e-30)))
            radial = background.radial_F(chi_float)[0]
            profile_rows = []
            for profile in profiles:
                values = profile.at(chi_float)
                error = max(float(np.max(np.abs(np.array([values[k] for k in ('H','M','DM','D2M')])-ref)/np.maximum(abs(ref),1e-30))),
                            abs(values['F']-radial)/abs(radial))
                profile_rows.append({'size':len(profile.nodes),'relative_error':error})
            rows.append({'chi':chi_float,'field_relative_error':field_error,'profile_checks':profile_rows,
                         'checks_pass':field_error<c['field_relative_tolerance'] and
                         max(r['relative_error'] for r in profile_rows)<c['profile_relative_tolerance']})
    return rows


def calculate(config):
    c, resources = config['calculation'], config['resources']
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        os.environ[name] = '1'
    nodes = np.geomspace(c['field_min'],c['field_max'],max(c['profile_sizes']))
    context = processes.get_context('spawn')
    with context.Pool(min(resources['workers'],os.cpu_count() or 1)) as pool:
        fields = pool.map(field_task,nodes.tolist())
    values = np.array([row['values'] for row in fields])
    profiles = []
    for size in c['profile_sizes']:
        step = (len(nodes)-1)//(size-1)
        if (size-1)*step != len(nodes)-1:
            raise ValueError('Require nested coefficient grids')
        profiles.append(Profile(nodes[::step],values[::step]))
    controls = control_checks(profiles,c)
    reduction = action_reduction_check()
    tasks = [(profile.pack(),chi,c) for profile in profiles for chi in c['chi_h']]
    tasks.append((profiles[-1].pack(),None,c))
    with context.Pool(min(resources['solver_workers'],len(tasks))) as pool:
        responses = pool.map(response_task,tasks)
    comparisons = []
    for chi in c['chi_h']:
        pair = [row for row in responses if row['chi_h']==chi]
        for kind in ('full','S_only'):
            for k,R in enumerate(c['radii']):
                a,b = [np.array(row['models'][kind]['runs'][-2]['rows'][k]['Y']) for row in pair]
                error = float(np.max(abs(a-b)))
                tol = c['response_absolute_tolerance']+c['response_relative_tolerance']*float(np.max(abs(b)))
                comparisons.append({'chi_h':chi,'model':kind,'R':R,'grid_difference':error,'tolerance':tol,'checks_pass':error<tol})
    timings = {'coefficient_workers':sorted(set(row['pid'] for row in fields)),
               'coefficient_seconds':sum(row['elapsed_seconds'] for row in fields),
               'solver_tasks':[{key:row.pop(key) for key in ('pid','elapsed_seconds')} for row in responses]}
    passed = all(row['checks_pass'] for row in controls+responses+comparisons) and reduction<1e-30
    return {'field_controls':controls,'action_reduction_error':reduction,'responses':responses,
            'grid_comparisons':comparisons,'coefficient_profiles':[dict(profile.pack(), F=profile.F_values.tolist()) for profile in profiles],
            'all_calculation_checks_pass':bool(passed),'full_EFT_remainder_bound':None,'lifetime':None,
            'asymptotic_Love_matrix':None,'full_metric_second_variation_independent':False,'novelty_claim':False}, timings


def deadline(signum, frame):
    raise TimeoutError('Frozen finite-boundary budget exceeded')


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
            report['status'] = 'CONDITIONAL_NLED_BOUNDARY_RESPONSE_CHECKED' if report['result']['all_calculation_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED',error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM,previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(report,indent=2,allow_nan=False)+'\n'
        if len(payload.encode())>config['resources']['derived_bytes_max']:
            raise ValueError('Derived size ceiling exceeded')
        path = OUTPUT/f'boundary_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path':str(path.relative_to(ROOT)),'sha256':digest(path.read_bytes()),'status':report['status'],
                          'elapsed_seconds':report['elapsed_seconds'],'error':report.get('error')},indent=2))
        if report['status']!='CONDITIONAL_NLED_BOUNDARY_RESPONSE_CHECKED':
            raise SystemExit(1)


if __name__=='__main__':
    main()
