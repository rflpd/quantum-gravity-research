#!/usr/bin/env python3
"""Finite classical characteristic response of the retained NS5 sector."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

import numpy as np
import scipy
from scipy.integrate import solve_ivp
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/ns5-pulse-response-v1/report.json'
RAW = ROOT / 'data/raw/ns5-pulse-response-v1'
PROTOCOL = ROOT / 'docs/ns5_pulse_response_protocol_20260930.md'
PARENT = ROOT / 'data/derived/ns5-tensor-interaction-v1/report.json'
PARENT_SHA = '365603ea1369428c0aba81b84707303fcbc0a14e117022fb19a96d0bef1b8a1c'
URL = 'https://arxiv.org/pdf/hep-th/9111056v1'
EXTENT = .5


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources(fetch=False):
    if sha(PARENT) != PARENT_SHA:
        raise ValueError('Parent interaction report changed')
    path, receipt = RAW / 'hep-th_9111056v1.pdf', RAW / 'receipt.json'
    if fetch and not path.exists():
        with urllib.request.urlopen(URL, timeout=60) as response:
            data, resolved = response.read(5*1024**2+1), response.url
        if not data.startswith(b'%PDF') or len(data) > 5*1024**2:
            raise ValueError('Unexpected source payload')
        RAW.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as stream:
            stream.write(data)
        record = dict(url=URL, resolved_url=resolved, bytes=len(data), sha256=sha(path),
                      retrieved_utc=datetime.now(timezone.utc).isoformat())
        with receipt.open('x') as stream:
            stream.write(json.dumps(record, indent=2)+'\n')
    record = json.loads(receipt.read_text())
    if sha(path) != record['sha256'] or path.stat().st_size != record['bytes']:
        raise ValueError('CGHS source receipt mismatch')
    return dict(parent_sha256=PARENT_SHA, cghs=record)


def symbolic():
    u, v = sp.symbols('u v', real=True)
    x, y, q = [sp.Function(name)(u, v) for name in ('X', 'Y', 'q')]
    phi, rho = -sp.log(x)/2, y-sp.log(x)/2
    coords = (u, v)
    metric = sp.Matrix([[0, -sp.exp(2*rho)/2], [-sp.exp(2*rho)/2, 0]])
    inverse = metric.inv()
    gamma = {(i, j, k): sp.simplify(sum(inverse[i, c]*(sp.diff(metric[c, k], coords[j])
                 +sp.diff(metric[c, j], coords[k])-sp.diff(metric[j, k], coords[c]))/2 for c in range(2)))
             for i in range(2) for j in range(2) for k in range(2)}
    ricci = sp.Matrix(2, 2, lambda i, j: sp.simplify(sum(
        sp.diff(gamma[c, i, j], coords[c])-sp.diff(gamma[c, i, c], coords[j])
        +sum(gamma[c, i, j]*gamma[d, c, d]-gamma[d, i, c]*gamma[c, j, d] for d in range(2))
        for c in range(2))))
    def hessian(field):
        return sp.Matrix(2, 2, lambda i, j: sp.diff(field, coords[i], coords[j])
                         -sum(gamma[c, i, j]*sp.diff(field, coords[c]) for c in range(2)))
    def dot(first, second):
        return (sp.Matrix([sp.diff(first, c) for c in coords]).T*inverse
                *sp.Matrix([sp.diff(second, c) for c in coords]))[0]
    xu, xv, qu, qv = sp.diff(x, u), sp.diff(x, v), sp.diff(q, u), sp.diff(q, v)
    q_rhs = -(xu*qv+xv*qu)/(2*x)
    evolution = {sp.diff(x, u, v): -sp.exp(2*y), sp.diff(y, u, v): -qu*qv/4,
                 sp.diff(q, u, v): q_rhs,
                 sp.diff(x, u, 2): 2*sp.diff(y, u)*xu-x*qu**2/2,
                 sp.diff(x, v, 2): 2*sp.diff(y, v)*xv-x*qv**2/2}
    qgradient = sp.Matrix([qu, qv])
    beta = ricci+2*hessian(phi)-qgradient*qgradient.T/2
    scalar = sp.trace(inverse*ricci)
    dilaton = scalar+4*sp.trace(inverse*hessian(phi))-4*dot(phi, phi)+4-dot(q, q)/2
    matter = sp.trace(inverse*hessian(q))-2*dot(phi, q)
    residuals = {f'metric_{i}{j}': sp.simplify(beta[i, j].subs(evolution)) for i, j in ((0, 0), (0, 1), (1, 1))}
    residuals['dilaton'] = sp.simplify(dilaton.subs(evolution))
    residuals['matter'] = sp.simplify(matter.subs(evolution))
    cu = sp.diff(x, u, 2)-2*sp.diff(y, u)*xu+x*qu**2/2
    cv = sp.diff(x, v, 2)-2*sp.diff(y, v)*xv+x*qv**2/2
    higher = {sp.diff(x, u, 2, v): -2*sp.exp(2*y)*sp.diff(y, u),
              sp.diff(x, u, v, 2): -2*sp.exp(2*y)*sp.diff(y, v)}
    residuals['constraint_u_propagation'] = sp.simplify(sp.diff(cu, v).subs(higher).subs(evolution))
    residuals['constraint_v_propagation'] = sp.simplify(sp.diff(cv, u).subs(higher).subs(evolution))
    mass = x+sp.exp(-2*y)*xu*xv
    residuals['mass_u'] = sp.simplify(sp.diff(mass, u).subs(evolution)+sp.exp(-2*y)*x*xv*qu**2/2)
    residuals['mass_v'] = sp.simplify(sp.diff(mass, v).subs(evolution)+sp.exp(-2*y)*x*xu*qv**2/2)
    residuals['mass_scalar'] = sp.simplify(mass-x+dot(x, x)/(4*x))
    return dict(residuals={key: str(value) for key, value in residuals.items()},
                all_zero=all(value == 0 for value in residuals.values()),
                forbidden_gauge_condition='Y=0 requires q_u*q_v=0; not a generic residual coordinate choice',
                constraint_boundary='rho=0 implies (log X)_{ss}=-q_s^2/2')


def pulse(coordinate):
    coordinate = np.asarray(coordinate, dtype=float)
    s = (coordinate-.1)/.3
    mask = (s > 0) & (s < 1)
    safe = np.where(mask, s, .5)
    values = np.where(mask, np.exp(4-1/(safe*(1-safe))), 0.)
    derivative = values*(1-2*safe)/(.3*safe**2*(1-safe)**2)
    return values, derivative


def vacuum(u, v):
    eu, ev = np.exp(np.asarray(u)/np.sqrt(2)), np.exp(-np.asarray(v)/np.sqrt(2))
    big_u, big_v = 2*eu-1, 1-2*ev
    x = 1-big_u*big_v
    y = np.log(2)/2+(np.asarray(u)-np.asarray(v))/(2*np.sqrt(2))
    return x, y, -np.sqrt(2)*eu*big_v, -np.sqrt(2)*ev*big_u


def boundary(coordinates, amplitude, sign):
    def rhs(t, state):
        return state[1], -.5*(amplitude*pulse(t)[1])**2
    solution = solve_ivp(rhs, (0, EXTENT), (np.log(2), sign/np.sqrt(2)),
                         method='DOP853', t_eval=coordinates, rtol=1e-12, atol=1e-14, max_step=.005)
    if not solution.success:
        raise RuntimeError(solution.message)
    z = solution.y[0]
    return np.column_stack((np.exp(z), z/2, amplitude*pulse(coordinates)[0]))


def diagonals(n):
    for total in range(2*n-1):
        i = np.arange(max(0, total-n+1), min(n-1, total)+1)
        yield i, total-i


def nonlinear(n, a, b):
    coordinates = np.linspace(0, EXTENT, n+1)
    h = EXTENT/n
    fields = np.zeros((n+1, n+1, 3))
    fields[:, 0] = boundary(coordinates, a, 1)
    fields[0, :] = boundary(coordinates, b, -1)
    maximum_iterations = 0
    for i, j in diagonals(n):
        lower, east, north = fields[i, j], fields[i+1, j], fields[i, j+1]
        base = east+north-lower
        candidate = base.copy()
        for iteration in range(25):
            middle = (lower+east+north+candidate)/4
            du = (east+candidate-lower-north)/(2*h)
            dv = (north+candidate-lower-east)/(2*h)
            if np.any(middle[:, 0] <= 0):
                raise ValueError('Characteristic evolution lost X positivity')
            rhs = np.column_stack((-np.exp(2*middle[:, 1]), -du[:, 2]*dv[:, 2]/4,
                   -(du[:, 0]*dv[:, 2]+dv[:, 0]*du[:, 2])/(2*middle[:, 0])))
            updated = base+h*h*rhs
            if np.max(abs(updated-candidate)) < 1e-13:
                candidate = updated
                maximum_iterations = max(maximum_iterations, iteration+1)
                break
            candidate = updated
        else:
            raise RuntimeError('Characteristic fixed-point iteration failed')
        fields[i+1, j+1] = candidate
    return fields, maximum_iterations


def constraint_norm(fields):
    h = EXTENT/(len(fields)-1)
    x, y, q = fields[..., 0], fields[..., 1], fields[..., 2]
    xu, xv = (x[2:, 1:-1]-x[:-2, 1:-1])/(2*h), (x[1:-1, 2:]-x[1:-1, :-2])/(2*h)
    yu, yv = (y[2:, 1:-1]-y[:-2, 1:-1])/(2*h), (y[1:-1, 2:]-y[1:-1, :-2])/(2*h)
    qu, qv = (q[2:, 1:-1]-q[:-2, 1:-1])/(2*h), (q[1:-1, 2:]-q[1:-1, :-2])/(2*h)
    cu = (x[2:, 1:-1]-2*x[1:-1, 1:-1]+x[:-2, 1:-1])/h**2-2*yu*xu+x[1:-1, 1:-1]*qu**2/2
    cv = (x[1:-1, 2:]-2*x[1:-1, 1:-1]+x[1:-1, :-2])/h**2-2*yv*xv+x[1:-1, 1:-1]*qv**2/2
    return float(max(np.max(abs(cu[2:-2, 2:-2])), np.max(abs(cv[2:-2, 2:-2]))))


def endpoint_derivatives(values, h):
    return ((3*values[-1, -1]-4*values[-2, -1]+values[-3, -1])/(2*h),
            (3*values[-1, -1]-4*values[-1, -2]+values[-1, -3])/(2*h))


def run_case(case):
    n, a, b = case
    fields, iterations = nonlinear(n, a, b)
    x, y, q = fields[..., 0], fields[..., 1], fields[..., 2]
    xu, xv = endpoint_derivatives(x, EXTENT/n)
    row = dict(n=n, a=a, b=b, endpoint=fields[-1, -1].tolist(),
               mass_endpoint=float(x[-1, -1]+np.exp(-2*y[-1, -1])*xu*xv),
               constraint_norm=constraint_norm(fields), min_x=float(x.min()),
               iterations=iterations,
               vacuum_endpoint_error=float(abs(x[-1, -1]-vacuum(EXTENT, EXTENT)[0])) if a == b == 0 else None)
    if n == 128 and a == b and abs(a) == .02:
        row['_parity_fields'] = fields
    return row


def cumulative_cells(source, h):
    result = np.zeros((len(source)+1, len(source)+1))
    result[1:, 1:] = h*h*np.cumsum(np.cumsum(source, axis=0), axis=1)
    return result


def mixed_response(n):
    h = EXTENT/n
    coordinates = np.linspace(0, EXTENT, n+1)
    modes = np.zeros((n+1, n+1, 2))
    modes[:, 0, 0], modes[0, :, 1] = pulse(coordinates)[0], pulse(coordinates)[0]
    for i, j in diagonals(n):
        x, _, xu, xv = vacuum((i+.5)*h, (j+.5)*h)
        lower, east, north = modes[i, j], modes[i+1, j], modes[i, j+1]
        numerator = east+north-lower-h/(4*x[:, None])*(xu[:, None]*(north-lower-east)+xv[:, None]*(east-lower-north))
        modes[i+1, j+1] = numerator/(1+h*(xu+xv)/(4*x))[:, None]
    du = (modes[1:, 1:]+modes[1:, :-1]-modes[:-1, 1:]-modes[:-1, :-1])/(2*h)
    dv = (modes[1:, 1:]+modes[:-1, 1:]-modes[1:, :-1]-modes[:-1, :-1])/(2*h)
    y_source = -(du[..., 0]*dv[..., 1]+du[..., 1]*dv[..., 0])/4
    mixed_y = cumulative_cells(y_source, h)
    centers = (coordinates[:-1]+coordinates[1:])/2
    _, middle_y, _, _ = vacuum(centers[:, None], centers[None, :])
    y_mid = (mixed_y[:-1, :-1]+mixed_y[1:, :-1]+mixed_y[:-1, 1:]+mixed_y[1:, 1:])/4
    mixed_x = cumulative_cells(-2*np.exp(2*middle_y)*y_mid, h)
    x, y, xu, _ = vacuum(EXTENT, centers)
    edge_derivative = np.diff(modes[-1, :, :], axis=0)/h
    mass_east = float(h*np.sum(-np.exp(-2*y)*x*xu*edge_derivative[:, 0]*edge_derivative[:, 1]))
    x, y, _, xv = vacuum(centers, EXTENT)
    edge_derivative = np.diff(modes[:, -1, :], axis=0)/h
    mass_north = float(h*np.sum(-np.exp(-2*y)*x*xv*edge_derivative[:, 0]*edge_derivative[:, 1]))
    _, y0, xu0, xv0 = vacuum(EXTENT, EXTENT)
    xu_ab, xv_ab = endpoint_derivatives(mixed_x, h)
    mass_geometric = float(mixed_x[-1, -1]+np.exp(-2*y0)*(xu_ab*xv0+xu0*xv_ab-2*mixed_y[-1, -1]*xu0*xv0))
    return dict(n=n, mixed_x=float(mixed_x[-1, -1]), mixed_y=float(mixed_y[-1, -1]),
                mass_east=mass_east, mass_north=mass_north,
                mass_path_error=abs(mass_east-mass_north), mass_geometric=mass_geometric,
                geometric_mass_error=abs(mass_geometric-(mass_east+mass_north)/2),
                max_mixed_y_source=float(np.max(abs(y_source))))


def tolerance(value):
    return max(1e-5, .005*abs(value))


def calculate(workers):
    metadata, algebra = sources(), symbolic()
    cases = [(n, a, b) for n in (128, 256, 512)
             for a, b in ((0., 0.), (.02, .02), (.02, -.02), (.01, .01), (.01, -.01))]
    cases.append((128, -.02, -.02))
    if workers == 1:
        rows = list(map(run_case, cases))
    else:
        with ProcessPoolExecutor(max_workers=workers) as executor:
            rows = list(executor.map(run_case, cases))
    lookup = {(r['n'], r['a'], r['b']): r for r in rows}
    positive = lookup[128, .02, .02].pop('_parity_fields')
    negative = lookup[128, -.02, -.02].pop('_parity_fields')
    parity = float(np.max(abs(positive-negative*np.array([1, 1, -1]))))
    mixed = [mixed_response(n) for n in (128, 256, 512)]
    comparisons = []
    for expected in mixed:
        for amplitude in (.02, .01):
            plus = lookup[expected['n'], amplitude, amplitude]
            minus = lookup[expected['n'], amplitude, -amplitude]
            response = (plus['endpoint'][0]-minus['endpoint'][0])/(2*amplitude**2)
            mass_response = (plus['mass_endpoint']-minus['mass_endpoint'])/(2*amplitude**2)
            comparisons.append(dict(n=expected['n'], amplitude=amplitude, mixed_x=response,
                                    mixed_mass=mass_response, x_error=abs(response-expected['mixed_x'])))
    fine, medium = mixed[-1], mixed[-2]
    fine_comparisons = comparisons[-2:]
    constraints = {str(n): max(r['constraint_norm'] for r in rows if r['n'] == n) for n in (128, 256, 512)}
    grid = np.linspace(0, EXTENT, 513)
    wrong_boundary = float(np.max(.5*vacuum(grid, 0)[0]*(.02*pulse(grid)[1])**2))
    checks = dict(symbolic=algebra['all_zero'],
                  vacuum=lookup[512, 0., 0.]['vacuum_endpoint_error'] < 1e-5,
                  parity=parity < 1e-11, positive_domain=min(r['min_x'] for r in rows) > 0,
                  mixed_refinement=abs(fine['mixed_x']-medium['mixed_x']) < tolerance(fine['mixed_x']),
                  mass_paths=fine['mass_path_error'] < tolerance(fine['mass_east']),
                  nonlinear_response=fine_comparisons[-1]['x_error'] < tolerance(fine['mixed_x']),
                  amplitude_halving=fine_comparisons[-1]['x_error'] <= fine_comparisons[0]['x_error']+max(1e-6, .1*fine_comparisons[0]['x_error']),
                  constraints=constraints['512'] < 1e-3 and constraints['512'] < constraints['128'],
                  invalid_boundary_control=wrong_boundary > .01)
    return dict(status='FINITE_CLASSICAL_NS5_MIXED_RESPONSE_NOT_QUANTUM_KERNEL',
                sources=metadata, script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                symbolic=algebra, rows=rows, mixed=mixed, comparisons=comparisons,
                parity_error=parity, constraints=constraints, invalid_boundary_constraint=wrong_boundary,
                requested_workers=workers, checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Classical finite characteristic diamond, not an asymptotic or quantum scattering amplitude.',
                             'Normalized scalar X and mass; action normalization, physical units and quantum state remain unspecified.',
                             'No constructed connected quantum/noise kernel or entanglement prediction.',
                             'Grid convergence is not proof of a controlled all-frequency string derivative expansion.',
                             'No global horizon state, equilibrium stability or many-worlds conclusion.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-source', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=8, choices=range(1, 9))
    args = parser.parse_args()
    sources(args.fetch_source)
    result = calculate(args.workers)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Pulse response replay differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'mixed', 'comparisons', 'constraints', 'parity_error')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Pulse response gate failed; report retained')
