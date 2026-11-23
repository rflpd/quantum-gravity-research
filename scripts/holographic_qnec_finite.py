#!/usr/bin/env python3
"""Finite-energy, vacuum-connected geodesic test of the smooth-shell QNEC gap."""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import scipy
from scipy.integrate import solve_bvp
import sympy as sp

import holographic_qnec_control as linear
import holographic_qnec_sources as source


ROOT = source.ROOT
OUT = ROOT/'data/derived/holographic-qnec-finite-v1/report.json'
PROTOCOL = ROOT/'docs/holographic_qnec_finite_protocol_20260930.md'


def mass(v, epsilon, a, thermal=False):
    if thermal:
        return np.zeros_like(v)+epsilon, np.zeros_like(v)
    M, Mp, _ = linear.profile(v, a)
    return epsilon*M, epsilon*Mp


def norm(states, epsilon, a, thermal=False):
    v, y, x, pv, h, px = states
    z = np.exp(y)
    m, _ = mass(v, epsilon, a, thermal)
    return -2*z*pv*h+(1-m*z*z)*h*h+z*z*px*px


def rhs(states, epsilon, a, thermal=False):
    v, y, x, pv, h, px = states
    z = np.exp(y)
    m, mv = mass(v, epsilon, a, thermal)
    return np.array([-z*h, (1-m*z*z)*h-z*pv, z*z*px,
                     .5*z*z*mv*h*h, m*z*z*h*h+z*pv*h-z*z*px*px,
                     np.zeros_like(v)])


def vacuum_guess(u, l, t, lam, direction, cutoff):
    D = l*l-2*direction*l*lam
    if D <= 0 or l <= 0 or cutoff <= 0 or direction not in (-1, 1):
        raise ValueError('Need positive spacelike interval, cutoff and null direction')
    radius = np.sqrt(D+4*cutoff*cutoff)/2
    U = np.arcsinh(np.sqrt(D)/(2*cutoff))
    X = (l-direction*lam)/(2*np.tanh(U))
    T = -lam/(2*np.tanh(U))
    tau = U*np.asarray(u)
    sn, cs = np.tanh(tau), 1/np.cosh(tau)
    z = radius*cs
    states = np.array([t+lam/2+T*sn-z, np.log(z), direction*lam/2+X*sn,
                       np.zeros_like(tau)-T/radius**2, -T/radius*cs-sn,
                       np.zeros_like(tau)+X/radius**2])
    return states, U


def vacuum_derivatives(l, cutoff, direction):
    first = -2*direction/np.sqrt(l*l+4*cutoff*cutoff)
    second = -4*(l*l+2*cutoff*cutoff)/(l*(l*l+4*cutoff*cutoff)**1.5)
    return first, second


def exact_static(l, lam, direction, cutoff, epsilon):
    with mp.workdps(50):
        ll, cc, ee = [mp.mpf(str(v)) for v in (l, cutoff, epsilon)]
        def area(x):
            dx, dt = ll-direction*x, -x
            if ee == 0:
                return 2*mp.asinh(mp.sqrt(dx*dx-dt*dt)/(2*cc))
            root = mp.sqrt(ee)
            C = (mp.cosh(root*dx)-(1-ee*cc*cc)*mp.cosh(root*dt))/(ee*cc*cc)
            return mp.acosh(C)
        x = mp.mpf(str(lam))
        return dict(area=float(area(x)), first=float(mp.diff(area, x)), second=float(mp.diff(area, x, 2)))


def algebra():
    v, y, x, pv, h, px = sp.symbols('v y x pv h px', real=True)
    m = sp.Function('m')(v)
    z = sp.exp(y)
    H = (-2*z*pv*h+(1-m*z*z)*h*h+z*z*px*px)/2
    states = (v, y, x, pv, h, px)
    expected = (-z*h, (1-m*z*z)*h-z*pv, z*z*px,
                z*z*sp.diff(m, v)*h*h/2, m*z*z*h*h+z*pv*h-z*z*px*px, 0)
    canonical = [sp.diff(H, p) for p in (pv, h, px)]+[-sp.diff(H, q) for q in (v, y, x)]
    equations = [str(sp.simplify(a-b)) for a, b in zip(canonical, expected)]
    conservation = sp.simplify(sum(sp.diff(H, q)*f for q, f in zip(states, expected)))
    return dict(canonical_residuals=equations, hamiltonian_derivative=str(conservation))


@lru_cache(maxsize=256)
def geodesic(l, t, lam, direction, epsilon, a, cutoff=.001, tolerance=1e-9, thermal=False):
    u = np.linspace(-1., 1., 401)
    guess, U = vacuum_guess(u, l, t, lam, direction, cutoff)
    left = np.array([t+lam-cutoff, np.log(cutoff), -l/2+direction*lam])
    right = np.array([t-cutoff, np.log(cutoff), l/2])
    def bc(ya, yb, p):
        return np.r_[ya[:3]-left, yb[:3]-right, norm(ya, epsilon, a, thermal)-1]
    result = solve_bvp(lambda u, y, p: p[0]*rhs(y, epsilon, a, thermal), bc,
                       u, guess, p=[U], tol=tolerance, bc_tol=tolerance/10, max_nodes=30000)
    audit = np.unique(np.r_[result.x, (result.x[1:]+result.x[:-1])/2])
    values = result.sol(audit)
    return dict(area=float(2*result.p[0]), first=float(-result.y[3, 0]-direction*result.y[5, 0]),
                status=int(result.status), message=str(result.message), nodes=int(len(result.x)),
                norm_error=float(np.max(abs(norm(values, epsilon, a, thermal)-1))),
                boundary_error=float(np.max(abs(bc(result.y[:, 0], result.y[:, -1], result.p)))),
                max_rms_residual=float(np.max(result.rms_residuals)),
                maximum_z=float(np.max(np.exp(values[1]))), minimum_v=float(np.min(values[0])),
                half_length=float(result.p[0]))


def gap(epsilon, A, direction, cutoff=.001, step=.0005, tolerance=1e-9):
    l, t, a = 2., 1., A/2
    curves = [geodesic(l, t, j*step, direction, epsilon, a, cutoff, tolerance) for j in (-2, -1, 0, 1, 2)]
    firsts = [c['first'] for c in curves]
    second = (firsts[0]-8*firsts[1]+8*firsts[3]-firsts[4])/(12*step)
    areas = [c['area'] for c in curves]
    area_first = (areas[0]-8*areas[1]+8*areas[3]-areas[4])/(12*step)
    area_second = (-areas[4]+16*areas[3]-30*areas[2]+16*areas[1]-areas[0])/(12*step**2)
    vfirst, vsecond = vacuum_derivatives(l, cutoff, direction)
    Mt = float(linear.profile(t, a)[0])
    value = Mt-((second-vsecond)+(firsts[2]**2-vfirst**2))/epsilon
    from_area = Mt-((area_second-vsecond)+(area_first**2-vfirst**2))/epsilon
    expected = linear.convolution_gap(l, t, a, direction)['value']
    return dict(epsilon=epsilon, A=A, direction=direction, cutoff=cutoff, step=step,
                tolerance=tolerance, value=value, area_value=from_area, linear=expected,
                difference=value-expected, relative_difference=(value-expected)/expected,
                normalized_difference=abs(value-expected)/(1+abs(expected)),
                momentum_length_difference=abs(value-from_area), curves=curves)


def calculate():
    identities = algebra()
    sources = source.sources()
    controls = []
    for epsilon in (0., .01):
        for direction in (-1, 1):
            for lam in (-.001, 0., .001):
                curve = geodesic(2., 1., lam, direction, epsilon, 8., thermal=True)
                exact = exact_static(2., lam, direction, .001, epsilon)
                controls.append(dict(epsilon=epsilon, direction=direction, lam=lam, curve=curve,
                                     exact=exact, area_error=abs(curve['area']-exact['area']),
                                     first_error=abs(curve['first']-exact['first'])))
    settings = ((16., -1), (16., 1), (64., 1))
    main = [gap(e, A, s) for A, s in settings for e in (.01, .005, .0025)]
    refinements = []
    for A, s in settings:
        base = next(r for r in main if (r['A'], r['direction'], r['epsilon']) == (A, s, .0025))
        for name, kwargs in (('step', dict(step=.00025)), ('cutoff', dict(cutoff=.0005)),
                             ('tolerance', dict(tolerance=1e-10))):
            row = gap(.0025, A, s, **kwargs)
            refinements.append(dict(kind=name, result=row, change=abs(row['value']-base['value']),
                                    relative_change=abs(row['value']-base['value'])/abs(base['linear']),
                                    normalized_change=abs(row['value']-base['value'])/(1+abs(base['linear']))))
    all_rows = main+[r['result'] for r in refinements]
    curves = [r['curve'] for r in controls]+[c for r in all_rows for c in r['curves']]
    convergence = []
    for A, s in settings:
        rows = [r for r in main if (r['A'], r['direction']) == (A, s)]
        noise = max(r['change'] for r in refinements if (r['result']['A'], r['result']['direction']) == (A, s))
        errors = [abs(r['difference']) for r in rows]
        convergence.append(dict(A=A, direction=s, absolute_errors=errors, refinement_scale=noise,
                                decreasing_or_below_noise=all(b < a or max(a, b) < 3*noise for a, b in zip(errors, errors[1:]))))
    checks = dict(hamiltonian=identities['hamiltonian_derivative'] == '0' and all(x == '0' for x in identities['canonical_residuals']),
                  bvp=all(c['status'] == 0 and c['half_length'] > 0 for c in curves),
                  norm=max(c['norm_error'] for c in curves) < 1e-7,
                  boundary=max(c['boundary_error'] for c in curves) < 1e-8,
                  static_area=max(r['area_error'] for r in controls) < 1e-7,
                  static_momentum=max(r['first_error'] for r in controls) < 1e-7,
                  refinement=max(r['normalized_change'] for r in refinements) < 1e-3,
                  momentum_length=max(r['momentum_length_difference']/(1+abs(r['linear'])) for r in all_rows) < 1e-3,
                  linear_limit=max(r['normalized_difference'] for r in main if r['epsilon'] == .0025) < .03,
                  decreasing=all(r['decreasing_or_below_noise'] for r in convergence))
    return dict(status='FINITE_ENERGY_VACUUM_CONNECTED_HOLOGRAPHIC_PILOT_NOT_NEW_PHYSICS',
                script_sha256=source.sha(Path(__file__)), protocol_sha256=source.sha(PROTOCOL),
                linear_script_sha256=source.sha(Path(linear.__file__)), linear_report_sha256=source.sha(linear.OUT),
                sources=sources, versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__, mpmath=mp.__version__),
                algebra=identities, controls=controls, main=main, refinements=refinements,
                convergence=convergence, checks={k: bool(v) for k, v in checks.items()},
                all_checks_pass=bool(all(checks.values())), novelty_established=False,
                global_hrt_minimality_proven=False, uniform_remainder_bound=None,
                bulk_quantum_entropy_computed=False,
                limitations=['Only the vacuum-connected extremal branch was numerically constructed.',
                             'Refinement differences are not certified error bounds.',
                             'Finite-cutoff vacuum subtraction does not remove mass-dependent regulator effects.',
                             'Classical large-c result only; no microscopic CFT, finite-c or many-worlds conclusion.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Finite-energy report already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Exact finite-energy report replay differs')
        print('Exact finite-energy report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(checks=report['checks'], convergence=report['convergence'],
                          main=[{k: r[k] for k in ('A', 'direction', 'epsilon', 'value', 'linear', 'relative_difference', 'momentum_length_difference')} for r in report['main']],
                          refinements=[{k: r[k] for k in ('kind', 'change', 'relative_change')} for r in report['refinements']]), indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Finite-energy gate failed; report retained')
