#!/usr/bin/env python3
"""Continuum high-energy audit of the retained geometric-noise tail."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import expit
import sympy as sp

import ns5_geometric_noise as parent


ROOT = parent.ROOT
OUT = ROOT / 'data/derived/ns5-noise-tail-v1/report.json'
PROTOCOL = ROOT / 'docs/ns5_noise_tail_protocol_20260930.md'
PARENT_SHA = '0066900d5097fb1d57b8c095b882861061aa6fd5a034c51ae925c6174c5e7ea8'
OMEGAS = (160., 224., 320.)
DELTAS = (0., 16., 40.)
BANDS = ((160., 256.), (256., 400.), (400., 800.), (800., 1600.), (1600., 3200.))
sha = parent.sha


def sources():
    if sha(parent.OUT) != PARENT_SHA:
        raise ValueError('Geometric-noise parent changed')
    report = json.loads(parent.OUT.read_text())
    if sha(Path(parent.__file__)) != report['script_sha256']:
        raise ValueError('Geometric-noise script changed')
    if report['all_checks_pass'] or report['checks']['tail']:
        raise ValueError('Expected retained failed parent tail gate')
    return parent.sources()


def symbolic():
    E, Ep, omega, delta, Z = sp.symbols('E Ep Omega delta Z', positive=True)
    # Two Wick contractions, two opposite channels, and dE dE'=dOmega ddelta/2.
    expression = 2*2*E*Ep/(16*sp.pi**2*Z**2)*sp.Rational(1, 2)
    residual = sp.simplify(expression.subs({E: (omega+delta)/2, Ep: (omega-delta)/2})
                           -(omega**2-delta**2)/(32*sp.pi**2*Z**2))
    return dict(pair_measure_residual=str(residual), all_zero=residual == 0,
                sobolev_bound='M0*||a4||_2^2/(32*pi*Z^2*Omega_max^6) for leading approximation only')


@lru_cache(maxsize=1)
def bump_derivatives():
    z = sp.symbols('z', real=True)
    value = sp.exp(1-1/(1-z*z))
    return [sp.lambdify(z, sp.diff(value, z, n), 'numpy') for n in (0, 1, 4)]


def norms(order):
    z, weights = leggauss(order)
    h, I = .12, parent.bump_integral()
    F, F1, F4 = [fn(z) for fn in bump_derivatives()]
    a, a1, a4 = F/(h*I), F1/(h*h*I), F4/(h**5*I)
    x = -.08+h*z
    X, f = 1+np.exp(2*x), expit(2*x)
    bx, bx1 = a/X, (a1-2*f*a)/X
    return dict(order=order, a0=float(h*weights@(a*a)), a1=float(h*weights@(a1*a1)),
                a4=float(h*weights@(a4*a4)), M0=float(2*np.pi*h*weights@(bx*bx)),
                M2=float(2*np.pi*h*weights@(bx1*bx1)), Z=float(h*weights@(a*f)))


def transforms(frequencies, order):
    t, wt = parent.quadrature(order, 0.)
    x, wx = parent.quadrature(order, -.08)
    phase = np.asarray(frequencies)[..., None]*t
    a = np.cos(phase)@wt
    bx = np.exp(1j*phase)@(wx/(1+np.exp(2*x)))
    return a, abs(bx)**2


def transform_tables():
    grid = np.arange(25602)*.125
    high, low = [[], []], [[], []]
    for start in range(0, len(grid), 512):
        block = grid[start:start+512]
        for store, order in ((high, 512), (low, 384)):
            a, bx = transforms(block, order)
            store[0].append(a)
            store[1].append(bx)
    high = [np.concatenate(v) for v in high]
    low = [np.concatenate(v) for v in low]
    a, bx = CubicSpline(grid, high[0]), CubicSpline(grid, high[1])
    trial = (np.arange(257)+.371)/257*3200
    expected_a, expected_bx = transforms(trial, 512)
    diagnostics = dict(time_order_error=float(max(abs(high[0]-low[0]))),
                       space_power_order_error=float(max(abs(high[1]-low[1]))),
                       time_interpolation_error=float(max(abs(a(trial)-expected_a))),
                       space_interpolation_error=float(max(abs(bx(trial)-expected_bx))))
    return a, bx, diagnostics


def panel_quadrature(left, right, order):
    edges = np.linspace(left, right, int(np.ceil((right-left)/32))+1)
    z, w = leggauss(order)
    mid, half = (edges[1:]+edges[:-1])/2, np.diff(edges)/2
    return (mid[:, None]+half[:, None]*z).ravel(), (half[:, None]*w).ravel()


def leading_integrals(case, a_hat, bx_power, norm):
    outer_order, inner_order = case
    z, w = leggauss(inner_order)
    rows = []
    for left, right in BANDS:
        omega, weights = panel_quadrature(left, right, outer_order)
        delta = omega[:, None]*(z[None, :]+1)/2
        inner = omega*np.sum(w*(omega[:, None]**2-delta**2)*bx_power(delta), axis=1)
        corner_delta = omega[:, None]-16+16*z[None, :]
        corner = 32*np.sum(w*(omega[:, None]**2-corner_delta**2)*bx_power(corner_delta), axis=1)
        factor = a_hat(omega)**2/(32*np.pi**2*norm['Z']**2)
        rows.append(dict(left=left, right=right, value=float(weights@(factor*inner)),
                         small_energy_corner=float(weights@(factor*corner))))
    return dict(outer_order=outer_order, inner_order=inner_order, bands=rows,
                total=sum(r['value'] for r in rows), small_energy_corner=sum(r['small_energy_corner'] for r in rows))


def analytic_bracket(norm, a_hat):
    omega, weights = panel_quadrature(0, 160, 64)
    values = a_hat(omega)**2
    I0 = np.pi*norm['a0']-weights@values
    I2 = np.pi*norm['a1']-weights@(omega**2*values)
    factor = 32*np.pi**2*norm['Z']**2
    if 160**2*norm['M0'] <= norm['M2']:
        raise ValueError('Chosen leading lower bound needs positive cutoff polynomial')
    return dict(I0_tail=float(I0), I2_tail=float(I2),
                lower=float((norm['M0']*I2-norm['M2']*I0)/factor),
                upper=float(norm['M0']*I2/factor),
                beyond_3200_bound=float(norm['M0']*norm['a4']/(32*np.pi*norm['Z']**2*3200**6)))


def pack(values):
    return dict(real=values.real.tolist(), imag=values.imag.tolist())


def unpack(values):
    return np.array(values['real'])+1j*np.array(values['imag'])


def radial_case(case):
    E, B = case
    if E <= 1:
        raise ValueError('This audit requires two-channel E>1 modes')
    p = np.sqrt(E*E-1)
    def rhs(x, state):
        return state[1], (parent.exterior.potential(x)-E*E)*state[0]
    initial = np.exp(1j*E*B)
    sol = solve_ivp(rhs, (-B, B), [initial, -1j*E*initial], method='DOP853',
                    rtol=1e-11, atol=1e-13, max_step=.05, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    y, yp = sol.y[:, -1]
    ain = .5*np.exp(1j*p*B)*(y+1j*yp/p)
    aout = .5*np.exp(-1j*p*B)*(y-1j*yp/p)
    reflection = aout/ain
    trans_H = ain.conjugate()-aout.conjugate()*aout/ain
    flux_I = abs(reflection)**2+E/(p*abs(ain)**2)
    flux_H = abs(reflection)**2+p/E*abs(trans_H)**2
    samples = []
    for order in (64, 96):
        x, _ = parent.quadrature(order, -.08)
        y, yp = sol.sol(x)
        psi = np.stack((y.conjugate()-aout.conjugate()/ain*y, y/ain))
        psix = np.stack((yp.conjugate()-aout.conjugate()/ain*yp, yp/ain))
        X, f = 1+np.exp(2*x), expit(2*x)
        norm = np.sqrt(4*np.pi*np.array([E, p])[:, None]*X[None, :])
        h, hx = psi/norm, (psix-f*psi)/norm
        samples.append(dict(order=order, h=pack(h), hx=pack(hx),
                            current_error=float(max(abs(np.imag(y.conjugate()*yp)/(-E)-1)))))
    print('Radial tail fixture complete: E=%g B=%g' % (E, B), flush=True)
    return dict(E=E, B=B, nfev=sol.nfev, flux_I_error=float(abs(flux_I-1)),
                flux_H_error=float(abs(flux_H-1)), reflection_probability=float(abs(reflection)**2), samples=samples)


def exact_density(first, second, order):
    sample1 = next(s for s in first['samples'] if s['order'] == order)
    sample2 = next(s for s in second['samples'] if s['order'] == order)
    h1, hx1, h2, hx2 = [unpack(s[key]) for s, key in ((sample1, 'h'), (sample1, 'hx'), (sample2, 'h'), (sample2, 'hx'))]
    x, weights = parent.quadrature(order, -.08)
    Z = weights@expit(2*x)
    vertex = ((hx1*weights)@hx2.T+first['E']*second['E']*(h1*weights)@h2.T)/(2*Z)
    channels = abs(vertex)**2
    return dict(total=float(channels.sum()), HH=float(channels[0, 0]), HI=float(channels[0, 1]),
                IH=float(channels[1, 0]), II=float(channels[1, 1]))


def calculate(workers):
    metadata, algebra = sources(), symbolic()
    norm_rows = [norms(n) for n in (384, 512)]
    a_hat, bx_power, transform_checks = transform_tables()
    leading = [leading_integrals(case, a_hat, bx_power, norm_rows[-1]) for case in ((24, 192), (32, 256))]
    bracket = analytic_bracket(norm_rows[-1], a_hat)
    energies = sorted({(omega+sign*delta)/2 for omega in OMEGAS for delta in DELTAS for sign in (-1, 1)})
    cases = [(E, B) for E in energies for B in (12, 16)]
    if workers == 1:
        rows = list(map(radial_case, cases))
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            rows = list(pool.map(radial_case, cases))
    lookup = {(r['E'], r['B']): r for r in rows}
    comparisons = []
    for omega in OMEGAS:
        _, bx0 = transforms(np.array([0.]), 512)
        scale = omega**2*float(bx0[0])/(32*np.pi**2*norm_rows[-1]['Z']**2)
        for delta in DELTAS:
            E, Ep = (omega+delta)/2, (omega-delta)/2
            data = [dict(B=B, order=order, **exact_density(lookup[E, B], lookup[Ep, B], order))
                    for B in (12, 16) for order in (64, 96)]
            _, power = transforms(np.array([delta]), 512)
            estimate = (omega**2-delta**2)*float(power[0])/(32*np.pi**2*norm_rows[-1]['Z']**2)
            fine = data[-1]
            comparisons.append(dict(Omega=omega, delta=delta, rows=data, leading=estimate,
                                    leading_relative_error=abs(fine['total']-estimate)/estimate,
                                    leading_scaled_error=abs(fine['total']-estimate)/scale,
                                    boundary_error=parent.exterior.relative(data[1]['total'], fine['total']),
                                    spatial_error=parent.exterior.relative(data[2]['total'], fine['total']),
                                    same_direction_fraction=(fine['HH']+fine['II'])/fine['total']))
    fine = leading[-1]
    norm_error = max(parent.exterior.relative(norm_rows[0][key], norm_rows[-1][key]) for key in ('a0', 'a1', 'a4', 'M0', 'M2', 'Z'))
    parent_report = json.loads(parent.OUT.read_text())
    parent_fine = parent_report['boxes'][-1]['quadratures'][-1]
    diagnostics = dict(leading_integral_error=parent.exterior.relative(leading[0]['total'], fine['total']),
                       norm_quadrature_error=norm_error,
                       remainder_bound_fraction=bracket['beyond_3200_bound']/fine['total'],
                       leading_small_energy_corner_fraction=fine['small_energy_corner']/fine['total'],
                       box_tail_relative_to_leading=parent.exterior.relative(parent_fine['above_pair_160'], fine['total']),
                       leading_tail_over_parent_total=fine['total']/parent_fine['variance'])
    checks = dict(symbolic=algebra['all_zero'],
                  flux=max(max(r['flux_I_error'], r['flux_H_error']) for r in rows) < 1e-7,
                  boundary=max(r['boundary_error'] for r in comparisons) < 1e-6,
                  spatial=max(r['spatial_error'] for r in comparisons) < 1e-6,
                  leading_overlap=max(r['leading_scaled_error'] for r in comparisons) < .005,
                  temporal=transform_checks['time_order_error'] < 1e-10,
                  spatial_transform=transform_checks['space_power_order_error'] < 1e-10,
                  interpolation=max(transform_checks['time_interpolation_error'], transform_checks['space_interpolation_error']) < 1e-9,
                  leading_integral=diagnostics['leading_integral_error'] < .0001,
                  norm_quadrature=norm_error < 1e-6,
                  leading_remainder=diagnostics['remainder_bound_fraction'] < .001,
                  parseval_bracket=(bracket['lower']-bracket['beyond_3200_bound']-1e-7*fine['total']
                                     <= fine['total'] <= bracket['upper']+1e-7*fine['total']))
    return dict(status='LEADING_CONTINUUM_TAIL_AUDIT_NOT_FULL_SPECTRUM_ERROR_BOUND',
                sources=metadata, parent_sha256=PARENT_SHA, script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__), requested_workers=workers,
                symbolic=algebra, norms=norm_rows, transform_checks=transform_checks, leading=leading,
                parseval_bracket=bracket, radial=rows, comparisons=comparisons, diagnostics=diagnostics,
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Asymptotic remainder bound applies only to leading traveling-wave expression.',
                             'Nine overlap fixtures do not bound exact corrections on the full continuum.',
                             'Small-energy corners are diagnosed within leading approximation, not solved exactly.',
                             'The parent 0.1% high-frequency acceptance failure is not changed by this audit.',
                             'No interacting string-state, finite-k correction, entanglement or novelty claim.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=32, choices=range(1, 33))
    args = parser.parse_args()
    result = calculate(args.workers)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Continuum tail exact replay differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'diagnostics', 'parseval_bracket', 'leading')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Continuum tail audit gate failed; report retained')
