#!/usr/bin/env python3
"""Flux-normalized coupled scattering in the specified local Dirac model."""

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

import numpy as np
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

import nled_boundary_response as boundary
from geometry_bridge_benchmark import ROOT, check_budget, digest

CONFIG = ROOT/'config/discovery_nled_scattering_v1.json'
CONTRACT = ROOT/'docs/nled_scattering_contract_20260918.md'
CONFIG_HASH = '57b1441fa31d4b17c78ee0b4009855a0abd21cbc136a83190ddc464ab2b35157'
CONTRACT_HASH = '491e2a8c9756d976c938c03230443e84bc48d5453ed9c51e5ae87f4a4a18e52f'
AMENDMENT = ROOT/'docs/nled_scattering_serialization_amendment_20260918.md'
AMENDMENT_HASH = '5a4ca704e1b0a7c0ebaca55c337bf53ec78a3ac09b572e085c916ad9490589eb'
PROFILE_LEDGER = ROOT/'data/derived/nled-boundary-v1/boundary_20260918T210009657446Z.json'
OUTPUT = ROOT/'data/derived/nled-scattering-v1'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH), (AMENDMENT, AMENDMENT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen scattering input changed')
    config = json.loads(CONFIG.read_text())
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {path}')
    boundary.load_config()
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def pack(matrix):
    matrix = np.asarray(matrix)
    return {'real':matrix.real.tolist(), 'imag':matrix.imag.tolist()}


def unpack(value):
    return np.array(value['real'])+1j*np.array(value['imag'])


class LoopModel(boundary.Model):
    def __init__(self, profile, chi, c, kind):
        self.cache = None
        super().__init__(profile, chi, c, kind)

    def coefficients(self, r):
        if self.cache is None or self.cache['r'] != r:
            self.cache = super().coefficients(r)
        return self.cache


class QuarticModel:
    def __init__(self, chi, c):
        self.eta, self.mu, self.j2 = c['eta'], 1+c['eta'], c['ell']*(c['ell']+1)
        self.kind, self.chi_h = 'quartic', chi
        self.lam = c['g']**2/(12*math.pi**2)
        self.a, self.b = self.lam*chi*chi/15, 7*self.lam*chi*chi/60
        if not 0 < self.eta < 1 or chi > .01:
            raise ValueError('Quartic control restricted to the frozen weak regime')
        self.rh = brentq(lambda r:self.coefficients(r)['f'], 1, 1.1, xtol=1e-14)

    def coefficients(self, r):
        a, b, eta = self.a, self.b, self.eta
        f = 1-self.mu/r+eta/r**2-a*eta/(5*r**6)
        A, E = 1-2*a/r**4, 1+(4*b-2*a)/r**4
        if r <= 0 or min(A, E) <= 0:
            raise ValueError('Invalid quartic exterior')
        return {'r':r, 'f':f, 'fp':self.mu/r**2-2*eta/r**3+6*a*eta/(5*r**7),
                'A':A, 'Ar':8*a/r**5, 'Arr':-40*a/r**6, 'E':E,
                'Lbar':eta/r**4-a*eta/r**8}

    potential = boundary.Model.potential


def asymptotic_coefficients(model):
    if model.j2 != 6:
        raise ValueError('Pilot asymptotic coefficients implemented only for ell2')
    eta, mu = model.eta, model.mu
    a = model.lam*model.chi_h**2/15
    b = 0. if model.kind in ('RN', 'S_only') else 7*a/4
    I = np.eye(2)
    f = {0:1., 1:-mu, 2:eta, 6:-a*eta/5}
    V = {2:6*I, 3:np.array([[-3*mu, 4*math.sqrt(eta)], [4*math.sqrt(eta), 0.]]),
         4:4*eta*I, 6:np.array([[0., 0.], [0., 20*a-24*b]]),
         7:np.array([[0., -4*math.sqrt(eta)*a], [-4*math.sqrt(eta)*a, -24*mu*a]]),
         8:np.array([[-8*a*eta/5, 0.], [0., 20*eta*a]])}
    return f, V


def jost_series(f, V, omega, sign, order):
    if omega <= 0 or sign not in (-1, 1) or not 0 <= order <= 8:
        raise ValueError('Require positive frequency, valid direction and order0..8')
    Q = [np.eye(2, dtype=complex)]
    for n in range(1, order+1):
        rest = np.zeros((2, 2), dtype=complex)
        for k, fk in f.items():
            m = n-1-k
            if 0 <= m < n:
                rest += m*(m+k+1)*fk*Q[m]
        for k, Vk in V.items():
            m = n+1-k
            if 0 <= m < n:
                rest -= Vk@Q[m]
        Q.append(rest/(sign*2j*omega*n))
    return Q


def jost_at(Q, r, f, omega, sign):
    value = sum(q/r**n for n, q in enumerate(Q))
    derivative = sum(-n*q/r**(n+1) for n, q in enumerate(Q) if n)
    if len(Q) == 1:
        derivative = np.zeros((2, 2), dtype=complex)
    return value, sign*1j*omega*value+f*derivative


def current(value, momentum):
    return (value.conj().T@momentum-momentum.conj().T@value)/(2j)


def extract(model, omega, r, state, order):
    f, V = asymptotic_coefficients(model)
    lapse = model.coefficients(r)['f']
    incoming = jost_at(jost_series(f, V, omega, -1, order), r, lapse, omega, -1)
    outgoing = jost_at(jost_series(f, V, omega, 1, order), r, lapse, omega, 1)
    psi, z = state[:4].reshape(2, 2), state[4:].reshape(2, 2)
    basis = np.block([[incoming[0], outgoing[0]], [incoming[1], outgoing[1]]])
    A = np.linalg.solve(basis, np.vstack((psi, z)))
    Ain, Aout = A[:2], A[2:]
    T = np.linalg.solve(Ain, np.eye(2))
    R = Aout@T
    absorption = T.conj().T@T
    reflected = R.conj().T@R
    residual = np.eye(2)-reflected-absorption
    self_error = max(np.max(abs(current(incoming[0], incoming[1])/omega+np.eye(2))),
                     np.max(abs(current(outgoing[0], outgoing[1])/omega-np.eye(2))))
    cross = incoming[0].conj().T@outgoing[1]-incoming[1].conj().T@outgoing[0]
    return {'R':pack(R), 'T':pack(T), 'absorption':pack(absorption),
            'reflected_probabilities':(abs(R)**2).tolist(),
            'gravitational_absorption':float(absorption[0, 0].real),
            'reflected_g_to_e':float(abs(R[1, 0])**2),
            'absorption_eigenvalues':np.linalg.eigvalsh(absorption).tolist(),
            'flux_error':float(np.max(abs(residual))),
            'reciprocity_error':float(np.max(abs(R-R.T))),
            'Jost_self_flux_error':float(self_error),
            'Jost_cross_flux_error':float(np.max(abs(cross))/(2*omega)),
            'incoming_condition':float(np.linalg.cond(Ain)),
            'doubled_transmission_flux_error':float(np.max(abs(np.eye(2)-reflected-4*absorption)))}


def angular_flux_checks(c):
    rows = []
    for ell in c['flux_ell']:
        j, k = ell*(ell+1), (ell-1)*(ell+2)
        for order in c['angular_orders']:
            x, weights = leggauss(order)
            p = Legendre.basis(ell)
            vector = (2*ell+1)/2*np.dot(weights, (1-x*x)*p.deriv()(x)**2)
            tensor = (2*ell+1)/4*np.dot(weights, (1-x*x)**2*p.deriv(2)(x)**2)
            gravity_weight, em_weight = tensor/2, k*vector/4
            error = max(abs(vector-j), abs(tensor-j*k/2), abs(gravity_weight-em_weight))
            rows.append({'ell':ell, 'order':order, 'vector_norm':float(vector), 'tensor_norm':float(tensor),
                         'gravity_weight_per_omega2':float(gravity_weight), 'EM_weight_per_omega2':float(em_weight),
                         'exact_common_weight':j*k/4, 'error':float(error), 'checks_pass':bool(error < 1e-10)})
    return rows


def flat_controls():
    omega = .37
    Q = jost_series({0:1.}, {2:6*np.eye(2)}, omega, 1, 8)
    expected = [np.eye(2), 3j*np.eye(2)/omega, -3*np.eye(2)/omega**2]
    coefficient_error = max(np.max(abs(q-(expected[n] if n < 3 else 0))) for n, q in enumerate(Q))
    errors = []
    for r in (3., 11.):
        value, momentum = jost_at(Q, r, 1., omega, 1)
        errors.append(float(np.max(abs(current(value, momentum)/omega-np.eye(2)))))
    return {'coefficient_error':float(coefficient_error), 'flux_errors':errors,
            'checks_pass':bool(max(coefficient_error, *errors) < 1e-10)}


def make_model(spec, c, profiles):
    if spec['kind'] == 'quartic':
        return QuarticModel(spec['chi_h'], c)
    profile = None if spec['kind'] == 'RN' else profiles[spec['nodes']]
    return LoopModel(profile, spec['chi_h'], c, spec['kind'])


def scalar_summary(sample):
    return np.concatenate((unpack(sample['absorption']).real.ravel(),
                           unpack(sample['absorption']).imag.ravel(),
                           np.array(sample['reflected_probabilities']).ravel()))


def run_case(args):
    spec, c, packed_profiles = args
    started = time.monotonic()
    profiles = {len(row['nodes']):boundary.Profile(row['nodes'], row['values']) for row in packed_profiles
                if len(row['nodes']) == spec['nodes']}
    model = make_model(spec, c, profiles)
    omega = spec['omega']
    fph = model.coefficients(model.rh)['fp']
    H1 = model.potential(model.rh)/(fph-2j*omega)
    if fph <= 0:
        raise ValueError('Require a simple outer horizon')
    def generator(r):
        f = model.coefficients(r)['f']
        return np.block([[np.zeros((2, 2)), np.eye(2)/f],
                         [model.potential(r)-omega*omega*np.eye(2)/f, np.zeros((2, 2))]])
    def rhs_complex(r, state):
        psi, z = state[:4].reshape(2, 2), state[4:].reshape(2, 2)
        f = model.coefficients(r)['f']
        return np.concatenate(((z/f).ravel(), ((model.potential(r)-omega*omega*np.eye(2)/f)@psi).ravel()))
    def rhs_real(r, state):
        value = rhs_complex(r, state[:8]+1j*state[8:])
        return np.concatenate((value.real, value.imag))
    def jac_real(r, state):
        G = np.kron(generator(r), np.eye(2))
        return np.block([[G, np.zeros((8, 8))], [np.zeros((8, 8)), G]])
    runs = []
    for offset in c['horizon_offsets']:
        delta = model.rh*offset
        start = model.rh+delta
        q = np.eye(2)+H1*delta
        z = -1j*omega*q+model.coefficients(start)['f']*H1
        initial = np.concatenate((q.ravel(), z.ravel()))
        initial_flux = float(np.max(abs(current(q, z)/omega+np.eye(2))))
        for method in c['solvers']:
            real = method == 'Radau'
            y0 = np.concatenate((initial.real, initial.imag)) if real else initial
            solution = solve_ivp(rhs_real if real else rhs_complex, (start, max(c['radii'])), y0,
                                 method=method, rtol=c['ode_rtol'], atol=c['ode_atol'],
                                 max_step=c['ode_max_step'], dense_output=True,
                                 **({'jac':jac_real} if real else {}))
            if not solution.success:
                raise ArithmeticError(solution.message)
            samples = []
            for radius in c['radii']:
                state = solution.sol(radius)
                state = state[:8]+1j*state[8:] if real else state
                for order in c['jost_orders']:
                    samples.append({'radius':radius, 'order':order, **extract(model, omega, radius, state, order)})
            state = solution.sol(max(c['radii']))
            state = state[:8]+1j*state[8:] if real else state
            plane = extract(model, omega, max(c['radii']), state, 0)
            runs.append({'offset':offset, 'method':method, 'initial_flux_error':initial_flux,
                         'nfev':solution.nfev, 'steps':len(solution.t)-1, 'samples':samples,
                         'plane_wave_negative_control':plane})
    reference = runs[-1]['samples'][-1]
    samples = [row for run in runs for row in run['samples']]
    spread = max(float(np.max(abs(scalar_summary(row)-scalar_summary(reference)))) for row in samples)
    maximum = {key:max(row[key] for row in samples) for key in
               ('flux_error', 'reciprocity_error', 'Jost_self_flux_error', 'Jost_cross_flux_error', 'incoming_condition')}
    eigenvalues = [v for row in samples for v in row['absorption_eigenvalues']]
    numerical = max(spread, *(value for key, value in maximum.items() if key != 'incoming_condition'),
                    *(run['initial_flux_error'] for run in runs))
    passed = numerical < c['numerical_tolerance'] and maximum['incoming_condition'] < c['incoming_condition_max']
    passed &= min(eigenvalues) > -c['numerical_tolerance'] and max(eigenvalues) < 1+c['numerical_tolerance']
    negative = min(row['doubled_transmission_flux_error'] for row in samples) > 10*c['numerical_tolerance']
    plane_difference = float(np.max(abs(scalar_summary(runs[-1]['plane_wave_negative_control'])-scalar_summary(reference))))
    rn_check = None
    if spec['kind'] == 'RN':
        D = asymptotic_coefficients(model)[1][3]
        eigen, O = np.linalg.eigh(D)
        rn_check = max(float(np.max(abs(O.T@model.potential(r)@O-
                   np.diag(6/r**2+eigen/r**3+4*model.eta/r**4)))) for r in (1.1, 3., 20.))
        passed &= rn_check < 1e-12
    return {'spec':spec, 'horizon':model.rh, 'runs':runs, 'reference':reference,
            'maximum_errors':maximum, 'probability_matrix_spread':spread,
            'plane_wave_probability_difference':plane_difference,
            'doubled_transmission_rejected':bool(negative), 'RN_diagonalization_error':rn_check,
            'checks_pass':bool(passed and negative), 'pid':os.getpid(), 'elapsed_seconds':time.monotonic()-started}


def specifications(c):
    specs = []
    for omega in c['omega']:
        specs.append({'omega':omega, 'chi_h':.01, 'kind':'RN', 'nodes':0})
        specs.append({'omega':omega, 'chi_h':.01, 'kind':'quartic', 'nodes':0})
        for chi in c['chi_h']:
            for kind in ('full', 'S_only'):
                specs.append({'omega':omega, 'chi_h':chi, 'kind':kind, 'nodes':c['primary_profile_nodes']})
                if chi == max(c['chi_h']):
                    specs.append({'omega':omega, 'chi_h':chi, 'kind':kind, 'nodes':c['control_profile_nodes']})
    return specs


def compare_cases(rows, c):
    by_spec = {(row['spec']['omega'], row['spec']['chi_h'], row['spec']['kind'], row['spec']['nodes']):row for row in rows}
    comparisons, contrasts = [], []
    for omega in c['omega']:
        for kind in ('full', 'S_only'):
            primary = by_spec[(omega, max(c['chi_h']), kind, c['primary_profile_nodes'])]
            control = by_spec[(omega, max(c['chi_h']), kind, c['control_profile_nodes'])]
            error = float(np.max(abs(scalar_summary(primary['reference'])-scalar_summary(control['reference']))))
            comparisons.append({'omega':omega, 'kind':kind, 'check':'profile', 'error':error,
                                'checks_pass':error < c['profile_tolerance']})
        primary = by_spec[(omega, .01, 'full', c['primary_profile_nodes'])]
        control = by_spec[(omega, .01, 'quartic', 0)]
        error = float(np.max(abs(scalar_summary(primary['reference'])-scalar_summary(control['reference']))))
        comparisons.append({'omega':omega, 'check':'weak_quartic', 'error':error,
                            'checks_pass':error < c['weak_quartic_tolerance']})
        for chi in c['chi_h']:
            full = by_spec[(omega, chi, 'full', c['primary_profile_nodes'])]
            restricted = by_spec[(omega, chi, 'S_only', c['primary_profile_nodes'])]
            spread = max(full['probability_matrix_spread'], restricted['probability_matrix_spread'])
            if chi == max(c['chi_h']):
                spread = max(spread, *(row['error'] for row in comparisons if row['omega'] == omega and row['check'] == 'profile'))
            delta = {key:full['reference'][key]-restricted['reference'][key] for key in
                     ('gravitational_absorption', 'reflected_g_to_e')}
            contrasts.append({'omega':omega, 'chi_h':chi, 'full_minus_S_only':delta,
                              'numerical_spread_proxy':spread,
                              'resolved':{key:abs(value) > c['contrast_resolution_factor']*spread for key, value in delta.items()}})
    return comparisons, contrasts


def calculate(config):
    c = config['calculation']
    profiles = json.loads(PROFILE_LEDGER.read_text())['result']['coefficient_profiles']
    tasks = [(spec, c, profiles) for spec in specifications(c)]
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[key] = '1'
    with processes.get_context('spawn').Pool(min(config['resources']['workers'], len(tasks))) as pool:
        rows = pool.map(run_case, tasks)
    timings = [{key:row.pop(key) for key in ('pid', 'elapsed_seconds')} for row in rows]
    angular, flat = angular_flux_checks(c), flat_controls()
    comparisons, contrasts = compare_cases(rows, c)
    passed = all(row['checks_pass'] for row in rows+angular+comparisons) and flat['checks_pass']
    return {'cases':rows, 'angular_flux_checks':angular, 'flat_Jost_control':flat,
            'comparisons':comparisons, 'contrasts':contrasts, 'all_calculation_checks_pass':bool(passed),
            'physical_asymptotic_channel_normalization_checked':all(row['checks_pass'] for row in angular),
            'full_metric_action_independently_varied':False, 'full_EFT_remainder_bound':None,
            'lifetime':None, 'observational_sensitivity':None, 'quantum_distinguishability':None,
            'novelty_claim':False}, timings


def deadline(signum, frame):
    raise TimeoutError('Frozen scattering budget exceeded')


def main():
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report = {'created_utc':created.isoformat(), 'config_sha256':CONFIG_HASH, 'contract_sha256':CONTRACT_HASH,
                  'serialization_amendment_sha256':AMENDMENT_HASH,
                  'script_sha256':digest(Path(__file__).read_bytes()), 'dependencies':config['dependencies'],
                  'new_retained_acquisition_bytes_in_numerical_batch':0}
        previous = signal.signal(signal.SIGALRM, deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'], report['worker_timings'] = calculate(config)
            report['status'] = ('COUPLED_SCATTERING_MODEL_CHECKED' if report['result']['all_calculation_checks_pass']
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
        path = OUTPUT/f'scattering_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path':str(path.relative_to(ROOT)), 'sha256':digest(path.read_bytes()),
                          'status':report['status'], 'elapsed_seconds':report['elapsed_seconds'],
                          'error':report.get('error')}, indent=2))
        if report['status'] != 'COUPLED_SCATTERING_MODEL_CHECKED':
            raise SystemExit(1)


if __name__ == '__main__':
    main()
