#!/usr/bin/env python3
"""Predict the nonlinear QNEC coefficient using an inhomogeneous Jacobi BVP."""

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
import holographic_qnec_finite as finite
import holographic_qnec_sources as source


ROOT = source.ROOT
PROTOCOL = ROOT/'docs/holographic_qnec_jacobi_protocol_20260930.md'
OUT = ROOT/'data/derived/holographic-qnec-jacobi-v1/report.json'


@lru_cache(maxsize=1)
def generated_derivatives():
    v, y, x, pv, h, px, e = sp.symbols('v y x pv h px epsilon', real=True)
    Y = (v, y, x, pv, h, px)
    M = sp.Function('M')(v)
    z = sp.exp(y)
    f = sp.Matrix([-z*h, (1-e*M*z*z)*h-z*pv, z*z*px,
                   e*z*z*sp.diff(M, v)*h*h/2, e*M*z*z*h*h+z*pv*h-z*z*px*px, 0])
    N = -2*z*pv*h+(1-e*M*z*z)*h*h+z*z*px*px
    J, force = f.jacobian(Y), f.diff(e)
    gradient = [sp.diff(N, q) for q in Y]
    m0, m1, m2 = sp.symbols('M0 M1 M2')
    replacements = {M: m0, sp.diff(M, v): m1, sp.diff(M, v, 2): m2}
    expressions = list(J)+list(force)+gradient+[sp.diff(N, e)]
    expressions = [item.xreplace(replacements) for item in expressions]
    fun = sp.lambdify((*Y, e, m0, m1, m2), expressions, modules='numpy', cse=True)
    return fun, [str(item) for item in expressions]


def derivatives(Y, epsilon, a, thermal=False):
    Y = np.asarray(Y)
    v = Y[0]
    if thermal:
        M, Mp, Mpp = np.ones_like(v), np.zeros_like(v), np.zeros_like(v)
    else:
        M, Mp, Mpp = linear.profile(v, a)
    raw = generated_derivatives()[0](*Y, epsilon, M, Mp, Mpp)
    values = np.array(np.broadcast_arrays(*raw, np.zeros_like(v))[:-1])
    return values[:36].reshape((6, 6)+v.shape), values[36:42], values[42:48], values[48]


def derivative_controls():
    states = ([.1, -.2, 0., .1, .7, .8], [-.2, -1., .3, -.05, -.4, 1.],
              [0., -.4, -.1, .2, .2, .5])
    rows = []
    step = 1e-6
    for raw in states:
        Y = np.array(raw)
        for epsilon in (0., .01):
            for thermal in (False, True):
                J, force, gradient, ne = derivatives(Y, epsilon, 8., thermal)
                numeric_J = np.empty((6, 6))
                numeric_gradient = np.empty(6)
                for i in range(6):
                    shift = np.eye(6)[i]*step
                    numeric_J[:, i] = (finite.rhs(Y+shift, epsilon, 8., thermal)-finite.rhs(Y-shift, epsilon, 8., thermal))/(2*step)
                    numeric_gradient[i] = (finite.norm(Y+shift, epsilon, 8., thermal)-finite.norm(Y-shift, epsilon, 8., thermal))/(2*step)
                numeric_force = (finite.rhs(Y, epsilon+step, 8., thermal)-finite.rhs(Y, epsilon-step, 8., thermal))/(2*step)
                numeric_ne = (finite.norm(Y, epsilon+step, 8., thermal)-finite.norm(Y, epsilon-step, 8., thermal))/(2*step)
                rows.append(dict(state=raw, epsilon=epsilon, thermal=thermal,
                                 jacobian_error=float(np.max(abs(J-numeric_J))),
                                 forcing_error=float(np.max(abs(force-numeric_force))),
                                 norm_gradient_error=float(np.max(abs(gradient-numeric_gradient))),
                                 norm_amplitude_error=float(abs(ne-numeric_ne))))
    return rows


@lru_cache(maxsize=256)
def response(lam, direction, A, cutoff=.001, tolerance=1e-10, order=8, thermal=False):
    l, t, a = 2., 1., A/2
    mesh = np.linspace(-1., 1., 401)
    base, U = finite.vacuum_guess(mesh, l, t, lam, direction, cutoff)
    _, _, left_gradient, left_force = derivatives(base[:, 0], 0., a, thermal)
    def coefficients(u):
        Y, _ = finite.vacuum_guess(u, l, t, lam, direction, cutoff)
        J, force, _, _ = derivatives(Y, 0., a, thermal)
        return finite.rhs(Y, 0., a, thermal), J, force
    def rhs(u, W, p):
        f, J, force = coefficients(u)
        return p[0]*f+U*(np.einsum('ijn,jn->in', J, W)+force)
    def jac(u, W, p):
        f, J, _ = coefficients(u)
        return U*J, f[:, None, :]
    def bc(left, right, p):
        return np.r_[left[:3], right[:3], left_gradient@left+left_force]
    def bc_jac(left, right, p):
        a, b = np.zeros((7, 6)), np.zeros((7, 6))
        a[:3, :3] = np.eye(3)
        b[3:6, :3] = np.eye(3)
        a[6] = left_gradient
        return a, b, np.zeros((7, 1))
    result = solve_bvp(rhs, bc, mesh, np.zeros_like(base), p=[0.], fun_jac=jac, bc_jac=bc_jac,
                       tol=tolerance, bc_tol=tolerance/10, max_nodes=30000)
    nodes, weights = linear.gauss(order)
    left, right = result.x[:-1], result.x[1:]
    mid, half = (left+right)/2, (right-left)/2
    points = (mid[:, None]+half[:, None]*nodes).ravel()
    quadrature_weights = (half[:, None]*weights).ravel()
    Y, _ = finite.vacuum_guess(points, l, t, lam, direction, cutoff)
    W = result.sol(points)
    v, y, _, pv, h, px = Y
    z = np.exp(y)
    if thermal:
        M, Mp = np.ones_like(v), np.zeros_like(v)
    else:
        M, Mp, _ = linear.profile(v, a)
    density = M*z*z*h*h
    variation = z*z*(Mp*W[0]*h*h+2*M*W[1]*h*h+2*M*h*W[4])
    integral = float(quadrature_weights@density)
    A1 = U*integral/2
    A2 = (result.p[0]*integral+U*float(quadrature_weights@variation))/4
    audit = np.unique(np.r_[result.x, (result.x[1:]+result.x[:-1])/2])
    Ya, _ = finite.vacuum_guess(audit, l, t, lam, direction, cutoff)
    _, _, gradient, ne = derivatives(Ya, 0., a, thermal)
    norm_variation = np.einsum('in,in->n', gradient, result.sol(audit))+ne
    return dict(lam=lam, direction=direction, A=A, cutoff=cutoff, tolerance=tolerance, order=order,
                thermal=thermal, A1=float(A1), A2=float(A2),
                A1_prime=float(-result.y[3, 0]-direction*result.y[5, 0]),
                length_derivative=float(2*result.p[0]), identity_error=float(abs(A1-2*result.p[0])),
                status=int(result.status), nodes=len(result.x),
                norm_error=float(np.max(abs(norm_variation))),
                boundary_error=float(np.max(abs(bc(result.y[:, 0], result.y[:, -1], result.p)))),
                max_rms_residual=float(np.max(result.rms_residuals)))


def static_coefficients(lam, direction, cutoff=.001):
    x = mp.mpf(lam)
    c = mp.mpf(str(cutoff))
    dx, dt = 2-direction*x, -x
    C0 = 1+(dx*dx-dt*dt)/(2*c*c)
    C1 = (dx**4-dt**4)/(24*c*c)+dt*dt/2
    C2 = (dx**6-dt**6)/(720*c*c)+dt**4/24
    D = C0*C0-1
    return C1/mp.sqrt(D), C2/mp.sqrt(D)-C0*C1*C1/(2*D**mp.mpf('1.5'))


def thermal_controls():
    rows = []
    with mp.workdps(50):
        for direction in (-1, 1):
            for lam in (-.001, 0., .001):
                actual = response(lam, direction, 16., thermal=True)
                A1, A2 = static_coefficients(str(lam), direction)
                first = mp.diff(lambda v: static_coefficients(v, direction)[0], mp.mpf(str(lam)))
                rows.append(dict(result=actual, exact_A1=str(A1), exact_A2=str(A2), exact_first=str(first),
                                 A1_error=float(abs(actual['A1']-A1)), A2_error=float(abs(actual['A2']-A2)),
                                 first_error=float(abs(actual['A1_prime']-first))))
    return rows


def first_difference(v, h):
    return (v[0]-8*v[1]+8*v[3]-v[4])/(12*h)


def second_difference(v, h):
    return (-v[4]+16*v[3]-30*v[2]+16*v[1]-v[0])/(12*h*h)


def prediction(A, direction, cutoff=.001, step=.0005, tolerance=1e-10, order=8, thermal=False):
    rows = [response(j*step, direction, A, cutoff, tolerance, order, thermal) for j in (-2, -1, 0, 1, 2)]
    A1prime = rows[2]['A1_prime']
    A1second = first_difference([r['A1_prime'] for r in rows], step)
    A2prime = first_difference([r['A2'] for r in rows], step)
    A2second = second_difference([r['A2'] for r in rows], step)
    A0prime, _ = finite.vacuum_derivatives(2., cutoff, direction)
    Mt = 1. if thermal else float(linear.profile(1., A/2)[0])
    q1 = Mt-A1second-2*A0prime*A1prime
    q2 = -A2second-2*A0prime*A2prime-A1prime*A1prime
    return dict(A=A, direction=direction, cutoff=cutoff, step=step, tolerance=tolerance,
                order=order, thermal=thermal, q1=q1, q2=q2, q2_without_square=q2+A1prime*A1prime,
                A1_prime=A1prime, A1_second=A1second, A2_prime=A2prime, A2_second=A2second, responses=rows)


def exact_thermal_q2(direction):
    with mp.workdps(50):
        A1prime = mp.diff(lambda x: static_coefficients(x, direction)[0], 0)
        A2prime = mp.diff(lambda x: static_coefficients(x, direction)[1], 0)
        A2second = mp.diff(lambda x: static_coefficients(x, direction)[1], 0, 2)
        A0prime = -2*direction/mp.sqrt(4+4*mp.mpf('.001')**2)
        value = -A2second-2*A0prime*A2prime-A1prime*A1prime
        return float(value)


def calculate():
    derivative_rows = derivative_controls()
    controls = thermal_controls()
    thermal_predictions = []
    for s in (-1, 1):
        row = prediction(16., s, thermal=True)
        row['exact_q2'] = exact_thermal_q2(s)
        row['error'] = abs(row['q2']-row['exact_q2'])
        thermal_predictions.append(row)
    settings = ((16., -1), (16., 1), (64., 1))
    predictions = [prediction(A, s) for A, s in settings]
    refinements = []
    for row in predictions:
        for name, kwargs in (('step', dict(step=.00025)), ('tolerance', dict(tolerance=1e-11)),
                             ('quadrature', dict(order=12)), ('cutoff', dict(cutoff=.0005))):
            refined = prediction(row['A'], row['direction'], **kwargs)
            refinements.append(dict(kind=name, prediction=refined, q1_change=abs(refined['q1']-row['q1']),
                                    q2_change=abs(refined['q2']-row['q2']),
                                    q2_relative_change=abs(refined['q2']-row['q2'])/abs(row['q2'])))
    # Only now read the finite-energy evidence: coefficients did not use it.
    pilot = json.loads(finite.OUT.read_text())
    if pilot['script_sha256'] != source.sha(Path(finite.__file__)):
        raise ValueError('Retained finite-energy script has changed')
    comparisons = []
    for old in pilot['main']:
        key = (old['A'], old['direction'])
        pred = next(r for r in predictions if (r['A'], r['direction']) == key)
        ref = [r for r in refinements if (r['prediction']['A'], r['prediction']['direction']) == key
               and r['kind'] in ('tolerance', 'quadrature')]
        e = old['epsilon']
        check = finite.gap(e, *key, tolerance=1e-10)
        noise = abs(check['value']-old['value'])+max(r['q1_change']+abs(e)*r['q2_change'] for r in ref)
        expected = pred['q1']+e*pred['q2']
        wrong = pred['q1']+e*pred['q2_without_square']
        original_error, remainder = old['value']-pred['q1'], old['value']-expected
        improvement = abs(original_error/remainder) if remainder else None
        comparisons.append(dict(A=key[0], direction=key[1], epsilon=e,
                                actual=old['value'], prediction=expected, wrong_prediction=wrong,
                                original_error=original_error, remainder=remainder,
                                wrong_remainder=old['value']-wrong, diagnostic_noise=noise,
                                improvement=improvement,
                                improvement_resolved=bool(abs(original_error) > 10*noise),
                                refined_direct=check))
    scaling = []
    for key in settings:
        rows = [r for r in comparisons if (r['A'], r['direction']) == key]
        for left, right in zip(rows, rows[1:]):
            resolved = all(abs(r['remainder']) > 10*r['diagnostic_noise'] for r in (left, right))
            ratio = left['remainder']/right['remainder'] if right['remainder'] else None
            status = ('PASS' if ratio is not None and 3 < ratio < 5 else 'FAIL') if resolved else 'UNRESOLVED'
            scaling.append(dict(A=key[0], direction=key[1], energies=[left['epsilon'], right['epsilon']],
                                ratio=ratio, resolved=resolved, status=status))
    all_predictions = predictions+thermal_predictions+[r['prediction'] for r in refinements]
    responses = [c['result'] for c in controls]+[c for r in all_predictions for c in r['responses']]
    curves = [c for r in comparisons for c in r['refined_direct']['curves']]
    checks = dict(derivatives=max(r[k] for r in derivative_rows for k in ('jacobian_error', 'forcing_error', 'norm_gradient_error', 'norm_amplitude_error')) < 1e-6,
                  bvp=all(r['status'] == 0 for r in responses+curves),
                  jacobi_norm=max(r['norm_error'] for r in responses) < 1e-8,
                  jacobi_boundary=max(r['boundary_error'] for r in responses) < 1e-9,
                  amplitude_identity=max(r['identity_error'] for r in responses) < 1e-8,
                  thermal_coefficients=max(r[k] for r in controls for k in ('A1_error', 'A2_error', 'first_error')) < 1e-8,
                  thermal_q2=max(r['error'] for r in thermal_predictions) < 1e-5,
                  square_negative_control=all(abs(r['q2_without_square']-r['exact_q2']) > .01 for r in thermal_predictions),
                  q1_refinement=max(r['q1_change']/(1+abs(r['prediction']['q1'])) for r in refinements) < 1e-5,
                  q2_refinement=max(r['q2_change']/(1+abs(r['prediction']['q2'])) for r in refinements) < 3e-5,
                  correction_improves=all(r['improvement'] is not None and r['improvement'] > 5 for r in comparisons if r['improvement_resolved']),
                  no_resolved_scaling_failure=all(r['status'] != 'FAIL' for r in scaling))
    return dict(status='NONLINEAR_QNEC_JACOBI_PREDICTION_NOT_NEW_PHYSICS',
                script_sha256=source.sha(Path(__file__)), protocol_sha256=source.sha(PROTOCOL),
                finite_script_sha256=source.sha(Path(finite.__file__)), finite_report_sha256=source.sha(finite.OUT),
                linear_script_sha256=source.sha(Path(linear.__file__)),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__, mpmath=mp.__version__),
                generated_expressions=generated_derivatives()[1], derivative_controls=derivative_rows,
                thermal_controls=controls, thermal_predictions=thermal_predictions,
                predictions=predictions, refinements=refinements, comparisons=comparisons, scaling=scaling,
                checks={k: bool(v) for k, v in checks.items()}, all_checks_pass=bool(all(checks.values())),
                all_scaling_resolved=all(r['resolved'] for r in scaling), novelty_established=False,
                uniform_remainder_bound=None, global_hrt_minimality_proven=False, bulk_quantum_entropy_computed=False,
                limitations=['Diagnostic noise is not a certified error bound.',
                             'Matched finite cutoff and endpoint stencil are not continuum extrapolation.',
                             'Only a vacuum-connected branch and classical leading-large-c entropy.',
                             'Jacobi methods for second-order holographic entropy are established prior art.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Jacobi report already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Exact Jacobi report replay differs')
        print('Exact Jacobi report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(checks=report['checks'], scaling=report['scaling'],
                          predictions=[{k: r[k] for k in ('A', 'direction', 'q1', 'q2', 'q2_without_square')} for r in report['predictions']],
                          comparisons=[{k: r[k] for k in ('A', 'direction', 'epsilon', 'remainder', 'diagnostic_noise', 'improvement')} for r in report['comparisons']]), indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Jacobi gate failed; report retained')
