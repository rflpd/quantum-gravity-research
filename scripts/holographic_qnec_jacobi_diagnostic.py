#!/usr/bin/env python3
"""Inspect two failed collocation refinements without altering their report."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp

import holographic_qnec_jacobi as jacobi


source, finite, linear = jacobi.source, jacobi.finite, jacobi.linear
OUT = source.ROOT/'data/derived/holographic-qnec-jacobi-v1/refinement_diagnostic.json'
PROTOCOL = source.ROOT/'docs/holographic_qnec_jacobi_diagnostic_20260930.md'


def diagnose(lam, initial_nodes):
    A, direction, cutoff, tolerance = 64., 1, .001, 1e-11
    mesh = np.linspace(-1., 1., initial_nodes)
    def vacuum(u):
        return finite.vacuum_guess(u, 2., 1., lam, direction, cutoff)
    base, U = vacuum(mesh)
    _, _, grad, forcing = jacobi.derivatives(base[:, 0], 0., A/2)
    def coefficients(u):
        Y, _ = vacuum(u)
        J, force, _, _ = jacobi.derivatives(Y, 0., A/2)
        return finite.rhs(Y, 0., A/2), J, force
    def rhs(u, W, p):
        f, J, force = coefficients(u)
        return p[0]*f+U*(np.einsum('ijn,jn->in', J, W)+force)
    def fun_jac(u, W, p):
        f, J, _ = coefficients(u)
        return U*J, f[:, None, :]
    def bc(ya, yb, p):
        return np.r_[ya[:3], yb[:3], grad@ya+forcing]
    def bc_jac(ya, yb, p):
        aa, bb = np.zeros((7, 6)), np.zeros((7, 6))
        aa[:3, :3], bb[3:6, :3], aa[6] = np.eye(3), np.eye(3), grad
        return aa, bb, np.zeros((7, 1))
    result = solve_bvp(rhs, bc, mesh, np.zeros_like(base), p=[0.], fun_jac=fun_jac,
                       bc_jac=bc_jac, tol=tolerance, bc_tol=tolerance/10, max_nodes=30000)
    left, right = result.x[:-1], result.x[1:]
    nodes, weights = linear.gauss(8)
    points = ((left+right)[:, None]/2+(right-left)[:, None]*nodes/2).ravel()
    weights = ((right-left)[:, None]*weights/2).ravel()
    Y, _ = vacuum(points)
    W = result.sol(points)
    z, h = np.exp(Y[1]), Y[4]
    M, Mp, _ = linear.profile(Y[0], A/2)
    integral = float(weights@(M*z*z*h*h))
    variation = z*z*(Mp*W[0]*h*h+2*M*W[1]*h*h+2*M*h*W[4])
    A1 = U*integral/2
    A2 = (result.p[0]*integral+U*float(weights@variation))/4
    audit = np.unique(np.r_[result.x, (left+right)/2])
    Ya, _ = vacuum(audit)
    _, _, g, ne = jacobi.derivatives(Ya, 0., A/2)
    norm_error = np.max(abs(np.einsum('in,in->n', g, result.sol(audit))+ne))
    index = int(np.argmax(result.rms_residuals))
    return dict(lam=lam, initial_nodes=initial_nodes, nodes=len(result.x), status=int(result.status),
                message=str(result.message), min_interval=float(np.min(right-left)),
                worst_interval=[float(left[index]), float(right[index])],
                intervals_above_tolerance=int(np.count_nonzero(result.rms_residuals > tolerance)),
                max_rms_residual=float(np.max(result.rms_residuals)), A1=float(A1), A2=float(A2),
                A1_prime=float(-result.y[3, 0]-direction*result.y[5, 0]),
                norm_error=float(norm_error), identity_error=float(abs(A1-2*result.p[0])),
                boundary_error=float(np.max(abs(bc(result.y[:, 0], result.y[:, -1], result.p)))))


def calculate():
    original = json.loads(jacobi.OUT.read_text())
    refined = next(r['prediction'] for r in original['refinements']
                   if r['kind'] == 'tolerance' and r['prediction']['A'] == 64.)
    rows = []
    for lam in (.0005, .001):
        prior = next(r for r in refined['responses'] if r['lam'] == lam)
        for initial in (401, 601):
            row = diagnose(lam, initial)
            row['coefficient_changes'] = {k: row[k]-prior[k] for k in ('A1', 'A2', 'A1_prime')}
            rows.append(row)
    replacements = [r for r in rows if r['initial_nodes'] == 601]
    points = [next((r for r in replacements if r['lam'] == old['lam']), old) for old in refined['responses']]
    first = points[2]['A1_prime']
    second = jacobi.first_difference([r['A1_prime'] for r in points], .0005)
    A2prime = jacobi.first_difference([r['A2'] for r in points], .0005)
    A2second = jacobi.second_difference([r['A2'] for r in points], .0005)
    A0prime, _ = finite.vacuum_derivatives(2., .001, 1)
    q1 = float(linear.profile(1., 32.)[0]-second-2*A0prime*first)
    q2 = float(-A2second-2*A0prime*A2prime-first*first)
    checks = dict(replacement_convergence=all(r['status'] == 0 and r['max_rms_residual'] <= 1e-11 for r in replacements),
                  norm=max(r['norm_error'] for r in replacements) < 1e-8,
                  boundary=max(r['boundary_error'] for r in replacements) < 1e-9,
                  identity=max(r['identity_error'] for r in replacements) < 1e-8,
                  coefficient_stability=max(abs(v) for r in replacements for v in r['coefficient_changes'].values()) < 1e-9)
    return dict(status='POST_FAILURE_INITIAL_MESH_DIAGNOSTIC_ORIGINAL_FAILURE_RETAINED',
                script_sha256=source.sha(Path(__file__)), protocol_sha256=source.sha(PROTOCOL),
                jacobi_script_sha256=source.sha(Path(jacobi.__file__)), original_report_sha256=source.sha(jacobi.OUT),
                rows=rows, reconstructed_refinement=dict(q1=q1, q2=q2, q1_change=q1-refined['q1'], q2_change=q2-refined['q2']),
                checks={k: bool(v) for k, v in checks.items()}, all_checks_pass=bool(all(checks.values())),
                original_report_gate_still_failed=True, root_cause_established=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Diagnostic already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Exact diagnostic replay differs')
        print('Exact diagnostic replay passed')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Diagnostic gate failed; report retained')
