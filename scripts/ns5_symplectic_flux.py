#!/usr/bin/env python3
"""Canonical-data and flux audit of the finite classical NS5 pulse problem."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import json
from pathlib import Path
import urllib.request

import numpy as np
import scipy
from scipy.integrate import quad
import sympy as sp

import ns5_pulse_response as pulse


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/ns5-symplectic-v1/report.json'
RAW = ROOT / 'data/raw/ns5-symplectic-v1'
PROTOCOL = ROOT / 'docs/ns5_symplectic_protocol_20260930.md'
PARENT = ROOT / 'data/derived/ns5-pulse-response-v1/report.json'
PARENT_SHA = '14b09cf113d00ee16d70fbfff02015fcc0ef8f114296d084070c897c4aa9b159'
PARENT_SCRIPT_SHA = 'a1d2614b459e15bbfdad67fc3b60327ab3a25ebc43287ec3cfad2c8c28271eaf'
SOURCE_IDS = ('1906.08616v3', '2008.10551v2')


def sources(fetch=False):
    if pulse.sha(PARENT) != PARENT_SHA or pulse.sha(Path(pulse.__file__)) != PARENT_SCRIPT_SHA:
        raise ValueError('Parent evidence changed')
    records = []
    for source_id in SOURCE_IDS:
        path, receipt = RAW / (source_id+'.pdf'), RAW / (source_id+'.json')
        if fetch and not path.exists():
            url = 'https://arxiv.org/pdf/'+source_id
            with urllib.request.urlopen(url, timeout=60) as response:
                data, resolved = response.read(8*1024**2+1), response.url
            if not data.startswith(b'%PDF') or len(data) > 8*1024**2:
                raise ValueError('Unexpected source payload')
            RAW.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as stream:
                stream.write(data)
            record = dict(url=url, resolved_url=resolved, bytes=len(data),
                          sha256=pulse.sha(path), retrieved_utc=datetime.now(timezone.utc).isoformat())
            with receipt.open('x') as stream:
                stream.write(json.dumps(record, indent=2)+'\n')
        record = json.loads(receipt.read_text())
        if record['sha256'] != pulse.sha(path) or record['bytes'] != path.stat().st_size:
            raise ValueError('Source receipt mismatch')
        records.append(record)
    return records


def symbolic():
    u, v, epsilon = sp.symbols('u v epsilon', real=True)
    fields = tuple(sp.Function(name)(u, v) for name in ('X', 'Y', 'q'))
    x, y, q = fields
    d1 = tuple(sp.Function(name)(u, v) for name in ('A', 'B', 'c'))
    d2 = tuple(sp.Function(name)(u, v) for name in ('D', 'E', 'f'))

    def variation(expression, direction):
        changed = expression.subs(dict(zip(fields, (f+epsilon*d for f, d in zip(fields, direction)))), simultaneous=True)
        return sp.diff(changed.doit(), epsilon).subs(epsilon, 0).doit()

    rho = y-sp.log(x)/2
    lagrangian = -2*(sp.diff(x, u)*sp.diff(y, v)+sp.diff(x, v)*sp.diff(y, u))+2*sp.exp(2*y)+x*sp.diff(q, u)*sp.diff(q, v)
    raw = 4*x*sp.diff(rho, u, v)-2*sp.diff(x, u)*sp.diff(x, v)/x+2*sp.exp(2*y)+x*sp.diff(q, u)*sp.diff(q, v)
    divergences = (2*x*sp.diff(y, v)-sp.diff(x, v), 2*x*sp.diff(y, u)-sp.diff(x, u))
    residuals = dict(action_divergence=sp.simplify(raw-lagrangian-sp.diff(divergences[0], u)-sp.diff(divergences[1], v)))
    euler = tuple(sp.diff(lagrangian, field)-sum(sp.diff(sp.diff(lagrangian, sp.diff(field, s)), s) for s in (u, v)) for field in fields)
    expected = (4*sp.diff(y, u, v)+sp.diff(q, u)*sp.diff(q, v),
                4*sp.diff(x, u, v)+4*sp.exp(2*y),
                -2*x*sp.diff(q, u, v)-sp.diff(x, u)*sp.diff(q, v)-sp.diff(x, v)*sp.diff(q, u))
    residuals.update({f'euler_{i}': sp.simplify(actual-target) for i, (actual, target) in enumerate(zip(euler, expected))})

    def theta(direction, coordinate):
        return sum(sp.diff(lagrangian, sp.diff(field, coordinate))*delta for field, delta in zip(fields, direction))

    currents = tuple(sp.expand(variation(theta(d2, s), d1)-variation(theta(d1, s), d2)) for s in (u, v))
    identity_rhs = sum(variation(eq, d2)*a-variation(eq, d1)*b for eq, a, b in zip(euler, d1, d2))
    residuals['off_shell_symplectic_identity'] = sp.simplify(sp.diff(currents[0], u)+sp.diff(currents[1], v)-identity_rhs)
    for i, (normal, tangent) in enumerate(((u, v), (v, u))):
        drho = d1[1]-d1[0]/(2*x)
        covariant_theta = (2*x*sp.diff(drho, tangent)-2*sp.diff(x, tangent)*drho
                           -2*sp.diff(x, tangent)*d1[0]/x+x*sp.diff(q, tangent)*d1[2])
        residuals[f'covariant_potential_{normal}'] = sp.simplify(covariant_theta-theta(d1, normal)-variation(divergences[i], d1))
    coefficient = sp.symbols('C', positive=True)
    gram = sp.diag(sp.Matrix([[0, 1], [-1, 0]]), sp.Matrix([[0, 1], [-1, 0]]))
    residuals['inverse_scale'] = sum((coefficient*gram).inv()-gram.inv()/coefficient)
    return dict(residuals={key: str(value) for key, value in residuals.items()},
                all_zero=all(value == 0 for value in residuals.values()),
                lagrangian=str(lagrangian), potentials=[str(theta(d1, s)) for s in (u, v)],
                currents=[str(value) for value in currents],
                convention='omega(delta1,delta2)=delta1 theta(delta2)-delta2 theta(delta1); C factored out',
                constraints='Conformal variation omits uu/vv equations; impose both original constraints separately.')


def paired_profiles(coordinates):
    f, _ = pulse.pulse(coordinates)
    return f, (np.asarray(coordinates)-.25)*f/.3


def normalization():
    values, errors = [], []
    for leg in ('u', 'v'):
        def integrand(s):
            x = pulse.vacuum(s, 0)[0] if leg == 'u' else pulse.vacuum(0, s)[0]
            return x*pulse.pulse(s)[0]**2/.3
        value, error = quad(integrand, .1, .4, epsabs=1e-13, epsrel=1e-13)
        values.append(float(value))
        errors.append(float(error))
    original = np.zeros((4, 4))
    original[0, 1], original[2, 3] = -values[0], -values[1]
    original -= original.T
    transform = np.diag([1., -1/values[0], 1., -1/values[1]])
    return dict(integrals=values, quadrature_errors=errors, original=original.tolist(),
                transform=transform.tolist(), normalized=(transform.T@original@transform).tolist())


def propagate_modes(n, transform):
    h = pulse.EXTENT/n
    coordinates = np.linspace(0, pulse.EXTENT, n+1)
    fields = np.zeros((n+1, n+1, 4))
    f, g = paired_profiles(coordinates)
    fields[:, 0, :2] = np.column_stack((f, g))
    fields[0, :, 2:] = np.column_stack((f, g))
    fields = fields@transform
    for i, j in pulse.diagonals(n):
        x, _, xu, xv = pulse.vacuum((i+.5)*h, (j+.5)*h)
        lower, east, north = fields[i, j], fields[i+1, j], fields[i, j+1]
        numerator = east+north-lower-h/(4*x[:, None])*(xu[:, None]*(north-lower-east)+xv[:, None]*(east-lower-north))
        fields[i+1, j+1] = numerator/(1+h*(xu+xv)/(4*x))[:, None]
    return fields


def mid(values):
    return (values[1:]+values[:-1])/2


def gram_flux(modes, x, h):
    values, derivatives = mid(modes), np.diff(modes, axis=0)/h
    return h*np.einsum('n,ni,nj->ij', mid(x), derivatives, values)-h*np.einsum('n,ni,nj->ij', mid(x), values, derivatives)


def linear_case(n):
    norm = normalization()
    fields = propagate_modes(n, np.array(norm['transform']))
    grid, h = np.linspace(0, pulse.EXTENT, n+1), pulse.EXTENT/n
    bottom = gram_flux(fields[:, 0], pulse.vacuum(grid, 0)[0], h)
    left = gram_flux(fields[0, :], pulse.vacuum(0, grid)[0], h)
    top = gram_flux(fields[:, -1], pulse.vacuum(grid, pulse.EXTENT)[0], h)
    right = gram_flux(fields[-1, :], pulse.vacuum(pulse.EXTENT, grid)[0], h)
    target = np.array(norm['normalized'])
    return dict(n=n, initial=(bottom+left).tolist(), top=top.tolist(), right=right.tolist(),
                future=(top+right).tolist(), initial_quadrature_error=float(np.max(abs(bottom+left-target))),
                future_error=float(np.max(abs(top+right-target))),
                flux_balance_error=float(np.max(abs(top+right-bottom-left))),
                cross_leg_initial=float((bottom+left)[0, 2]))


def edge_current(background, first, second, h):
    b, a, d = mid(background), mid(first), mid(second)
    db, da, dd = np.diff(background, axis=0)/h, np.diff(first, axis=0)/h, np.diff(second, axis=0)/h
    gravity = -2*(da[:, 1]*d[:, 0]-dd[:, 1]*a[:, 0]+da[:, 0]*d[:, 1]-dd[:, 0]*a[:, 1])
    matter_fixed_x = b[:, 0]*(da[:, 2]*d[:, 2]-dd[:, 2]*a[:, 2])
    matter_varying_x = db[:, 2]*(a[:, 0]*d[:, 2]-d[:, 0]*a[:, 2])
    result = dict(gravity=float(h*np.sum(gravity)), matter_fixed_x=float(h*np.sum(matter_fixed_x)),
                  matter_varying_x=float(h*np.sum(matter_varying_x)))
    result['matter'] = result['matter_fixed_x']+result['matter_varying_x']
    result['total'] = result['gravity']+result['matter']
    return result


def nonlinear_edges(case):
    n, a, b = case
    fields, _ = pulse.nonlinear(n, a, b)
    return (case, dict(bottom=fields[:, 0].copy(), left=fields[0, :].copy(),
                       top=fields[:, -1].copy(), right=fields[-1, :].copy()))


def nonlinear_flux(n, epsilon, lookup):
    background = lookup[n, .02, .02]
    first_plus, first_minus = lookup[n, .02+epsilon, .02], lookup[n, .02-epsilon, .02]
    second_plus, second_minus = lookup[n, .02, .02+epsilon], lookup[n, .02, .02-epsilon]
    edges = {}
    for key in background:
        first = (first_plus[key]-first_minus[key])/(2*epsilon)
        second = (second_plus[key]-second_minus[key])/(2*epsilon)
        edges[key] = edge_current(background[key], first, second, pulse.EXTENT/n)
    initial = {key: edges['bottom'][key]+edges['left'][key] for key in edges['bottom']}
    future = {key: edges['top'][key]+edges['right'][key] for key in initial}
    return dict(n=n, epsilon=epsilon, edges=edges, initial=initial, future=future,
                balance_error=abs(future['total']-initial['total']))


def calculate(workers):
    records, algebra, norm = sources(), symbolic(), normalization()
    derivative_cases = [(n, 1e-5) for n in (128, 256, 512)]+[(256, 5e-6)]
    cases = set()
    for n, epsilon in derivative_cases:
        cases.update(((n, .02, .02), (n, .02+epsilon, .02), (n, .02-epsilon, .02),
                      (n, .02, .02+epsilon), (n, .02, .02-epsilon)))
    if workers == 1:
        lookup = dict(map(nonlinear_edges, sorted(cases)))
    else:
        with ProcessPoolExecutor(max_workers=workers) as executor:
            lookup = dict(executor.map(nonlinear_edges, sorted(cases)))
    linear = [linear_case(n) for n in (128, 256, 512)]
    nonlinear = [nonlinear_flux(n, epsilon, lookup) for n, epsilon in derivative_cases]
    derivative_change = abs(nonlinear[1]['future']['total']-nonlinear[-1]['future']['total'])
    target = np.kron(np.eye(2), [[0, 1], [-1, 0]])
    checks = dict(symbolic=algebra['all_zero'],
                  analytic_normalization=bool(np.max(abs(np.array(norm['normalized'])-target)) < 1e-11),
                  linear_flux=linear[-1]['future_error'] < 1e-3,
                  linear_refinement=linear[-1]['future_error'] < linear[0]['future_error'],
                  cross_leg_isotropic=all(row['cross_leg_initial'] == 0 for row in linear),
                  nonlinear_initial_isotropic=all(row['initial']['total'] == 0 for row in nonlinear),
                  nonlinear_flux=nonlinear[2]['balance_error'] < 1e-4,
                  nonlinear_refinement=nonlinear[2]['balance_error'] < nonlinear[0]['balance_error'],
                  derivative_stability=derivative_change < 1e-5)
    return dict(status='CANONICAL_DATA_GATE_NOT_QUANTUM_STATE_OR_CHANNEL', sources=records,
                parent_sha256=PARENT_SHA, parent_script_sha256=PARENT_SCRIPT_SHA,
                script_sha256=pulse.sha(Path(__file__)), protocol_sha256=pulse.sha(PROTOCOL),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                requested_workers=workers, nonlinear_case_count=len(cases), symbolic=algebra,
                normalization=norm, linear=linear, nonlinear=nonlinear,
                derivative_change=derivative_change, checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Fixed null chart; residual constraints imposed by parent initial-value problem.',
                             'No full gravitational null boundary/corner action or gauge quotient constructed.',
                             'Real symplectic profiles are not positive-frequency modes or a specified quantum state.',
                             'Two-amplitude family is isotropic, not a complete two-mode phase space.',
                             'Overall physical action normalization C and quantum noise remain unspecified.',
                             'Classical consistency check within an existing action, not new physics.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-sources', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=16, choices=range(1, 33))
    args = parser.parse_args()
    sources(args.fetch_sources)
    result = calculate(args.workers)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Symplectic report replay differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'normalization', 'linear', 'nonlinear', 'derivative_change')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Symplectic gate failed; report retained')
