#!/usr/bin/env python3
"""Independent multiple shooting for the failed tight Jacobi refinements."""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve

import holographic_qnec_jacobi as jacobi


finite, linear, source = jacobi.finite, jacobi.linear, jacobi.source
OUT = source.ROOT/'data/derived/holographic-qnec-jacobi-v1/multiple_shooting.json'
PROTOCOL = source.ROOT/'docs/holographic_qnec_jacobi_shooting_20260930.md'


def vacuum(u, lam):
    return finite.vacuum_guess(np.asarray(u), 2., 1., lam, 1, .001)


@lru_cache(maxsize=16)
def trajectory(lam, segments, rtol, atol, thermal):
    edges = np.linspace(-1., 1., segments+1)
    base, U = vacuum(edges, lam)
    n = 6*(segments+1)+1
    matrix, target = np.zeros((n, n)), np.zeros(n)
    integrations = []
    def rhs(u, g):
        Y, _ = vacuum(u, lam)
        J, force, _, _ = jacobi.derivatives(Y, 0., 32., thermal)
        result = U*J@g.reshape(6, 8)
        result[:, 6] += finite.rhs(Y, 0., 32., thermal)
        result[:, 7] += U*force
        return result.ravel()
    for i, (left, right) in enumerate(zip(edges[:-1], edges[1:])):
        initial = np.zeros((6, 8))
        initial[:, :6] = np.eye(6)
        result = solve_ivp(rhs, (left, right), initial.ravel(), method='DOP853',
                           rtol=rtol, atol=atol, dense_output=True)
        integrations.append(result)
        end = result.y[:, -1].reshape(6, 8)
        block = slice(6*i, 6*i+6)
        matrix[block, block] = -end[:, :6]
        matrix[block, 6*(i+1):6*(i+2)] = np.eye(6)
        matrix[block, -1] = -end[:, 6]
        target[block] = end[:, 7]
    row = 6*segments
    matrix[row:row+3, :3] = np.eye(3)
    matrix[row+3:row+6, 6*segments:6*segments+3] = np.eye(3)
    _, _, gradient, forcing = jacobi.derivatives(base[:, 0], 0., 32., thermal)
    matrix[-1, :6] = gradient
    target[-1] = -forcing
    solution = solve(matrix, target)
    return dict(edges=edges, integrations=integrations, U=U, V=solution[-1], solution=solution,
                condition=float(np.linalg.cond(matrix)), residual=float(np.max(abs(matrix@solution-target))))


def evaluate(state, segment, points):
    vec = np.r_[state['solution'][6*segment:6*segment+6], state['V'], 1.]
    values = state['integrations'][segment].sol(points).reshape(6, 8, -1)
    return np.einsum('ikn,k->in', values, vec)


def calculate_case(lam, segments=16, rtol=1e-12, atol=1e-14, order=32, thermal=False):
    state = trajectory(lam, segments, rtol, atol, thermal)
    integral, variation_integral = 0., 0.
    norm_error, ode_error = 0., 0.
    nodes, weights = linear.gauss(order)
    for i, (left, right) in enumerate(zip(state['edges'][:-1], state['edges'][1:])):
        points = (left+right)/2+(right-left)*nodes/2
        weights_here = (right-left)*weights/2
        Y, _ = vacuum(points, lam)
        W = evaluate(state, i, points)
        z, h = np.exp(Y[1]), Y[4]
        if thermal:
            M, Mp = np.ones_like(z), np.zeros_like(z)
        else:
            M, Mp, _ = linear.profile(Y[0], 32.)
        integral += float(weights_here@(M*z*z*h*h))
        variation_integral += float(weights_here@(z*z*(Mp*W[0]*h*h+2*M*W[1]*h*h+2*M*h*W[4])))
        _, _, gradient, ne = jacobi.derivatives(Y, 0., 32., thermal)
        norm_error = max(norm_error, float(np.max(abs(np.einsum('in,in->n', gradient, W)+ne))))
        audit = left+(right-left)*np.array([.2, .4, .6, .8])
        step = 1e-5
        samples = [evaluate(state, i, audit+j*step) for j in (-2, -1, 1, 2)]
        numeric = (samples[0]-8*samples[1]+8*samples[2]-samples[3])/(12*step)
        Ya, _ = vacuum(audit, lam)
        J, force, _, _ = jacobi.derivatives(Ya, 0., 32., thermal)
        expected = state['V']*finite.rhs(Ya, 0., 32., thermal)+state['U']*(np.einsum('ijn,jn->in', J, evaluate(state, i, audit))+force)
        ode_error = max(ode_error, float(np.max(abs(numeric-expected))))
    A1 = state['U']*integral/2
    A2 = (state['V']*integral+state['U']*variation_integral)/4
    return dict(lam=lam, segments=segments, rtol=rtol, atol=atol, order=order, thermal=thermal,
                A1=float(A1), A2=float(A2), A1_prime=float(-state['solution'][3]-state['solution'][5]),
                all_integrations_success=all(r.success for r in state['integrations']),
                nfev=sum(r.nfev for r in state['integrations']), matrix_condition=state['condition'],
                matching_residual=state['residual'], identity_error=float(abs(A1-2*state['V'])),
                norm_error=norm_error, finite_difference_ode_error=ode_error)


def calculate():
    original = json.loads(jacobi.OUT.read_text())
    refined = next(r['prediction'] for r in original['refinements']
                   if r['kind'] == 'tolerance' and r['prediction']['A'] == 64.)
    controls = []
    thermal = calculate_case(0., thermal=True)
    with mp.workdps(50):
        A1, A2 = jacobi.static_coefficients('0', 1)
        first = mp.diff(lambda x: jacobi.static_coefficients(x, 1)[0], 0)
        controls.append(dict(result=thermal, A1_error=float(abs(thermal['A1']-A1)),
                             A2_error=float(abs(thermal['A2']-A2)), first_error=float(abs(thermal['A1_prime']-first))))
    rows = []
    for lam in (.0005, .001):
        prior = next(r for r in refined['responses'] if r['lam'] == lam)
        for name, kwargs in (('base', {}), ('segments', dict(segments=24)),
                             ('tolerance', dict(rtol=2e-13, atol=2e-15)), ('quadrature', dict(order=48))):
            row = calculate_case(lam, **kwargs)
            row['kind'] = name
            row['collocation_changes'] = {k: row[k]-prior[k] for k in ('A1', 'A2', 'A1_prime')}
            rows.append(row)
    changes = []
    for row in rows:
        base = next(r for r in rows if r['lam'] == row['lam'] and r['kind'] == 'base')
        changes.append(dict(lam=row['lam'], kind=row['kind'], differences={k: row[k]-base[k] for k in ('A1', 'A2', 'A1_prime')}))
    points = [next((r for r in rows if r['lam'] == old['lam'] and r['kind'] == 'base'), old) for old in refined['responses']]
    A0prime, _ = finite.vacuum_derivatives(2., .001, 1)
    first = points[2]['A1_prime']
    second = jacobi.first_difference([r['A1_prime'] for r in points], .0005)
    A2prime = jacobi.first_difference([r['A2'] for r in points], .0005)
    A2second = jacobi.second_difference([r['A2'] for r in points], .0005)
    q1 = float(linear.profile(1., 32.)[0]-second-2*A0prime*first)
    q2 = float(-A2second-2*A0prime*A2prime-first*first)
    all_cases = rows+[thermal]
    checks = dict(integrations=all(r['all_integrations_success'] for r in all_cases),
                  matching=max(r['matching_residual'] for r in all_cases) < 1e-9,
                  norm=max(r['norm_error'] for r in all_cases) < 1e-8,
                  amplitude_identity=max(r['identity_error'] for r in all_cases) < 1e-8,
                  ode_audit=max(r['finite_difference_ode_error'] for r in all_cases) < 1e-6,
                  static_coefficients=max(c[k] for c in controls for k in ('A1_error', 'A2_error', 'first_error')) < 1e-9,
                  coefficient_refinement=max(abs(v) for r in changes for v in r['differences'].values()) < 1e-9,
                  collocation_agreement=max(abs(v) for r in rows for v in r['collocation_changes'].values()) < 1e-9)
    return dict(status='INDEPENDENT_MULTIPLE_SHOOTING_ORIGINAL_COLLOCATION_FAILURES_RETAINED',
                script_sha256=source.sha(Path(__file__)), protocol_sha256=source.sha(PROTOCOL),
                jacobi_script_sha256=source.sha(Path(jacobi.__file__)), original_report_sha256=source.sha(jacobi.OUT),
                controls=controls, rows=rows, refinements=changes,
                reconstructed_refinement=dict(q1=q1, q2=q2, q1_change=q1-refined['q1'], q2_change=q2-refined['q2']),
                checks={k: bool(v) for k, v in checks.items()}, all_checks_pass=bool(all(checks.values())),
                original_report_gate_still_failed=True, collocation_root_cause_established=False,
                error_bound_certified=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Multiple shooting report already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Exact multiple shooting replay differs')
        print('Exact multiple shooting replay passed')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Independent integration gate failed; report retained')
