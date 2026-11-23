#!/usr/bin/env python3
"""Nonextremal finite gg master response with moving-horizon controls."""

from datetime import datetime, timezone
import fcntl
from fractions import Fraction as F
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

import nled_log_response as logarithm
from geometry_bridge_benchmark import ROOT, check_budget, digest

CONFIG = ROOT/'config/discovery_nled_finite_v1.json'
CONTRACT = ROOT/'docs/nled_finite_contract_20260918.md'
CONFIG_HASH = 'f9749be7b729bd5e2c1187fe32dd2f2d9bc1311cdbd72da86b70f73bb880a527'
CONTRACT_HASH = '5e33618f7a69db7dee8d1ebd64c347ad7224a19733911b259da8c2d5e1e94939'
AMENDMENT = ROOT/'docs/nled_finite_precision_amendment_20260918.md'
AMENDMENT_HASH = '5764028e0e7009d5c214cdc6dfc81c615d2619b439eed90f581c1ea3126a9a11'
OUTPUT = ROOT/'data/derived/nled-finite-v1'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH), (AMENDMENT, AMENDMENT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen finite-response input changed')
    config = json.loads(CONFIG.read_text())
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {path}')
    logarithm.load_config()
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def parameters(root, a, b):
    root, a, b = logarithm.parameters(root, a, b)
    if root == 1:
        raise ValueError('Moving-horizon expansion requires nonextremal charge')
    return root, a, b


def candidate(root, a, b):
    root, a, b = parameters(root, a, b)
    eta = root*root
    return -eta*(a*(60-50*eta+18*eta*eta)-b*(120-80*eta+24*eta*eta))/25


def rn_column(r, root):
    eta = root*root
    return (np.array([r**3-eta*eta/r, -root*(r*r-eta)]),
            np.array([3*r*r+eta*eta/(r*r), -2*root*r]),
            np.array([6*r-2*eta*eta/r**3, -2*root]))


def source_powers(root, a, b):
    root, a, b = parameters(root, a, b)
    eta = root*root
    P = {3:np.array([F(1), F(0)]), 2:np.array([F(0), -root]),
         0:np.array([F(0), root*eta]), -1:np.array([-eta*eta, F(0)])}
    source = {}
    for n, matrix in logarithm.variation_coefficients(root, a, b).items():
        for power, column in P.items():
            source[power-n] = source.get(power-n, 0)+matrix@column
    for power, column in P.items():
        source[power-8] = source.get(power-8, 0)+a*eta*power*(power-7)*column/5
    return source


def taylor(powers, order):
    coefficients = [np.zeros_like(next(iter(powers.values()))) for _ in range(order+1)]
    for power, value in powers.items():
        factor = F(1)
        for k in range(order+1):
            coefficients[k] += factor*value
            factor *= F(power-k, k+1)
    return coefficients


def horizon_series(root, a, b, order=6):
    root, a, b = parameters(root, a, b)
    if order < 1:
        raise ValueError('Positive series order required')
    eta, mu = root*root, 1+root*root
    I = logarithm.exact_matrix([[1, 0], [0, 1]])
    D = logarithm.exact_matrix([[-3*mu, 4*root], [4*root, 0]])
    f = taylor({0:np.array(F(1)), -1:np.array(-mu), -2:np.array(eta)}, order+1)
    V = taylor({-2:6*I, -3:D, -4:4*eta*I}, order)
    S = taylor(source_powers(root, a, b), order)
    y = [np.array([F(0), F(0)])]
    residuals = []
    for m in range(order):
        rest = sum(V[k]@y[m-k] for k in range(m+1))+S[m]
        for k in range(2, m+2):
            n = m-k+2
            rest -= n*(m+1)*f[k]*y[n]
        y.append(rest/((m+1)**2*f[1]))
        residuals.append((m+1)**2*f[1]*y[-1]-rest)
    return y, residuals


def exact_response(root, a, b):
    root, a, b = parameters(root, a, b)
    eta = root*root
    route = logarithm.exact_routes(root, a, b)
    density = {n-6:matrix[0, 0] for n, matrix in route['density'].items() if matrix[0, 0] != 0}
    if any(power <= 1 for power in density):
        raise ArithmeticError('Nonconvergent gg integral')
    integral = sum((value/F(power-1) for power, value in density.items()), F(0))
    p, dp, _ = rn_column(F(1), root)
    surface = -a*eta*(p@dp)/5
    expected_surface = -a*eta*(3+2*eta-4*eta*eta-eta**4)/5
    result = -(integral+surface)/5
    expected = candidate(root, a, b)
    return {'density':density, 'integral':integral, 'surface':surface,
            'Kgg':result, 'candidate':expected, 'without_surface':-integral/5,
            'checks_pass':bool(result == expected and surface == expected_surface)}


def tail(density, radius):
    return sum(value*radius**(1-power)/(power-1) for power, value in density.items())


def high_precision_checks(root, a, b, c):
    exact = exact_response(root, a, b)
    series, _ = horizon_series(root, a, b)
    with mp.workdps(c['dps']):
        root, a, b = map(logarithm.number, (root, a, b))
        eta, one = root*root, mp.mpf(1)
        def integrand(r):
            # Infinite-range nodes need precision for the r^-8 / r^-2 hierarchy.
            with mp.extradps(20+max(0, int(mp.ceil(8*mp.log10(r))))):
                p, dp, _ = (mp.matrix(v.tolist()) for v in rn_column(r, root))
                dV = mp.matrix([[mp.diff(lambda eps:logarithm.full_potential(1/r, eta, eps*a, eps*b)[i, j], 0)
                                 for j in range(2)] for i in range(2)])
                return (p.T*dV*p-a*eta/(5*r**6)*(dp.T*dp))[0]
        integral = mp.quad(integrand, [one, 2, 5, mp.inf])
        integral_error = abs(integral-logarithm.number(exact['integral']))
        dh = a*eta/(5*(1-eta))
        p, dp, ddp = (mp.matrix(v.tolist()) for v in rn_column(one, root))
        dVh = mp.matrix([[mp.diff(lambda eps:logarithm.full_potential(one, eta, eps*a, eps*b)[i, j], 0)
                         for j in range(2)] for i in range(2)])
        slope_expected = (dVh*p-6*a*eta*dp/5+a*eta*ddp/5)/(1-eta)

        def moving_horizon(eps):
            f = lambda r:(1-1/r)*(1-eta/r)-eps*a*eta/(5*r**6)
            rh = mp.findroot(f, (one, one+mp.mpf('0.01')))
            fp = (1+eta)/rh**2-2*eta/rh**3+6*eps*a*eta/(5*rh**7)
            ph = mp.matrix(rn_column(rh, root)[0].tolist())
            slope = logarithm.full_potential(1/rh, eta, eps*a, eps*b)*ph/fp
            return rh, slope

        differences = []
        for step in map(logarithm.number, c['horizon_difference_steps']):
            plus, minus = moving_horizon(step), moving_horizon(-step)
            differences.append(((plus[0]-minus[0])/(2*step), (plus[1]-minus[1])/(2*step)))
        dh_measured = (4*differences[1][0]-differences[0][0])/3
        slope_measured = (4*differences[1][1]-differences[0][1])/3-dh*ddp
        horizon_error = max(abs(dh_measured-dh), max(abs(v) for v in slope_measured-slope_expected))
        # Compare the full-potential derivative to the independently expanded forcing.
        series_error = max(abs(slope_expected[i]-logarithm.number(series[1][i])) for i in range(2))
        passed = max(integral_error, horizon_error, series_error) < c['analytic_tolerance']
        return {'integral':mp.nstr(integral, 45), 'integral_error':float(integral_error),
                'horizon_shift_derivative':mp.nstr(dh_measured, 45),
                'horizon_slope_error':float(horizon_error), 'forcing_series_error':float(series_error),
                'checks_pass':bool(passed)}


def radial_checks(root, a, b, c):
    exact = exact_response(root, a, b)
    series, residuals = horizon_series(root, a, b, c['series_order'])
    series = np.array(series, dtype=float)
    forcing = {n:np.array(v, dtype=float) for n, v in source_powers(root, a, b).items()}
    density = {n:float(v) for n, v in exact['density'].items()}
    root, a, b = map(float, (F(root), F(a), F(b)))
    eta, mu = root*root, 1+root*root
    I = np.eye(2)
    D = np.array([[-3*mu, 4*root], [4*root, 0.]])
    f = lambda r:(1-1/r)*(1-eta/r)
    V = lambda r:6*I/r**2+D/r**3+4*eta*I/r**4
    def rhs(r, state):
        source = sum(value*r**n for n, value in forcing.items())
        return np.concatenate((state[2:]/f(r), V(r)@state[:2]+source))
    def jacobian(r, state):
        return np.block([[np.zeros((2, 2)), I/f(r)], [V(r), np.zeros((2, 2))]])
    runs = []
    for offset in c['horizon_offsets']:
        start = 1+offset
        initial_y = sum(row*offset**n for n, row in enumerate(series))
        initial_dy = sum(n*row*offset**(n-1) for n, row in enumerate(series) if n)
        initial = np.concatenate((initial_y, f(start)*initial_dy))
        for method in c['solvers']:
            options = {'jac':jacobian} if method == 'Radau' else {}
            solution = solve_ivp(rhs, (start, max(c['radii'])), initial, method=method,
                                 rtol=c['ode_rtol'], atol=c['ode_atol'], max_step=c['ode_max_step'],
                                 dense_output=True, **options)
            if not solution.success:
                raise ArithmeticError(solution.message)
            samples = []
            for radius in c['radii']:
                y, z = np.split(solution.sol(radius), 2)
                p, dp, _ = rn_column(float(radius), root)
                terms = np.concatenate((p*z, -f(radius)*dp*y))
                W = math.fsum(terms)
                B = -a*eta*float(p@dp)/(5*radius**6)
                remaining = tail(density, float(radius))
                result = -(W+B+remaining)/5
                samples.append({'R':radius, 'Kgg':result, 'error':abs(result-float(exact['Kgg'])),
                                'W':W, 'surface_R':B, 'integral_tail':remaining,
                                'without_tail':-(W+B)/5,
                                'Wronskian_subtraction_scale':float(sum(abs(terms))),
                                'roundoff_proxy':float(np.finfo(float).eps*sum(abs(terms))/5)})
            runs.append({'offset':offset, 'method':method, 'nfev':solution.nfev,
                         'nsteps':len(solution.t)-1, 'samples':samples})
    max_error = max(row['error'] for run in runs for row in run['samples'])
    return {'runs':runs, 'maximum_error':max_error,
            'exact_series_residuals_zero':all(v == 0 for row in residuals for v in row),
            'checks_pass':bool(max_error < c['radial_absolute_tolerance'] and
                              all(v == 0 for row in residuals for v in row))}


def formal_source_comparison(setting):
    radius, kappa, e, c2 = (F(setting[key]) for key in ('Rplus', 'kappa', 'e', 'c2'))
    if min(radius, kappa, e, c2) <= 0:
        raise ValueError('Positive normalization required')
    a = 16*e**4*c2/(kappa*kappa*radius*radius)
    formal = -28*a/25
    published = -F(448, 25)*e**4*c2/(kappa*kappa*radius*radius)
    return {'normalization':setting, 'formal_limit_Kgg':str(formal), 'AppE_E9_gg':str(published),
            'controlled_extremal_solution':False, 'checks_pass':formal == published}


def case_task(args):
    root, coupling, c = args
    started = time.monotonic()
    a, b = F(coupling['a']), F(coupling['b'])
    exact = exact_response(root, a, b)
    numeric = high_precision_checks(root, a, b, c)
    radial = radial_checks(root, a, b, c)
    wrong_endpoint = None if a == 0 else exact['without_surface'] != exact['Kgg']
    missing_tail = None if a == b == 0 else any(abs(sample['without_tail']-float(exact['Kgg'])) >
                      10*c['radial_absolute_tolerance'] for run in radial['runs'] for sample in run['samples'])
    output = {'sqrt_eta':root, 'coupling':coupling,
              'exact':{key:({str(n):str(v) for n, v in value.items()} if isinstance(value, dict)
                           else value if isinstance(value, bool) else str(value)) for key, value in exact.items()},
              'fixed_basis_metric_ratio':str(-exact['Kgg']/4),
              'high_precision':numeric, 'radial':radial,
              'omitted_endpoint_rejected':wrong_endpoint, 'omitted_tail_rejected':missing_tail,
              'checks_pass':bool(exact['checks_pass'] and numeric['checks_pass'] and radial['checks_pass']
                                 and wrong_endpoint is not False and missing_tail is not False),
              'pid':os.getpid(), 'elapsed_seconds':time.monotonic()-started}
    return output


def calculate(config):
    c = config['calculation']
    tasks = [(root, coupling, c) for root in c['sqrt_eta'] for coupling in c['couplings']]
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[key] = '1'
    with processes.get_context('spawn').Pool(min(config['resources']['workers'], len(tasks))) as pool:
        rows = pool.map(case_task, tasks)
    timings = [{key:row.pop(key) for key in ('pid', 'elapsed_seconds')} for row in rows]
    comparisons = [formal_source_comparison(setting) for setting in c['source_normalizations']]
    passed = all(row['checks_pass'] for row in rows+comparisons)
    return {'cases':rows, 'formal_source_comparisons':comparisons, 'all_calculation_checks_pass':passed,
            'finite_fixed_master_basis_gg_checked':passed, 'full_finite_Love_matrix':None,
            'gauge_worldline_contact_matching':None, 'full_EFT_remainder_bound':None,
            'lifetime':None, 'observational_sensitivity':None, 'novelty_claim':False}, timings


def deadline(signum, frame):
    raise TimeoutError('Frozen finite-response budget exceeded')


def main():
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report = {'created_utc':created.isoformat(), 'config_sha256':CONFIG_HASH,
                  'contract_sha256':CONTRACT_HASH, 'script_sha256':digest(Path(__file__).read_bytes()),
                  'precision_amendment_sha256':AMENDMENT_HASH,
                  'dependencies':config['dependencies'], 'new_retained_acquisition_bytes':0}
        previous = signal.signal(signal.SIGALRM, deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'], report['worker_timings'] = calculate(config)
            report['status'] = ('FINITE_GG_MODEL_CHECKED' if report['result']['all_calculation_checks_pass']
                                else 'CHECK_FAILURES_PRESERVED')
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(report, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Derived size ceiling exceeded')
        path = OUTPUT/f'finite_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path':str(path.relative_to(ROOT)), 'sha256':digest(path.read_bytes()),
                          'status':report['status'], 'elapsed_seconds':report['elapsed_seconds'],
                          'error':report.get('error')}, indent=2))
        if report['status'] != 'FINITE_GG_MODEL_CHECKED':
            raise SystemExit(1)


if __name__ == '__main__':
    main()
