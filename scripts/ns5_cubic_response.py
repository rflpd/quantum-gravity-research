#!/usr/bin/env python3
"""Cubic NS5 tensor response with nonlinear canonical input corrections."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from functools import lru_cache
from itertools import combinations_with_replacement
import json
import math
from pathlib import Path
import urllib.request

import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.integrate import solve_ivp
import sympy as sp

import ns5_pulse_response as base
import ns5_symplectic_flux as canonical


ROOT = base.ROOT
OUT = ROOT / 'data/derived/ns5-cubic-v1/report.json'
PROTOCOL = ROOT / 'docs/ns5_cubic_protocol_20260930.md'
RAW = ROOT / 'data/raw/ns5-cubic-v1'
PARENT_SHA = '69e9027e636265e0bc5c5155799fb72041595f8df0fde5793da54025e0dd1ba7'
PAIRS = list(combinations_with_replacement(range(4), 2))
TRIPLES = list(combinations_with_replacement(range(4), 3))
DIRECTIONS = ((1., 0., 0., 0.), (1., 0., 1., 0.), (1., 0., -1., 0.), (1., .5, 1., -.5))


def sources(fetch=False):
    if base.sha(canonical.OUT) != PARENT_SHA:
        raise ValueError('Canonical parent changed')
    parent = json.loads(canonical.OUT.read_text())
    if base.sha(Path(canonical.__file__)) != parent['script_sha256']:
        raise ValueError('Canonical input implementation changed')
    canonical.sources()
    path, receipt = RAW / '2211.09140v2.pdf', RAW / 'receipt.json'
    if fetch and not path.exists():
        url = 'https://arxiv.org/pdf/2211.09140v2'
        with urllib.request.urlopen(url, timeout=60) as response:
            data, resolved = response.read(8*1024**2+1), response.url
        if not data.startswith(b'%PDF') or len(data) > 8*1024**2:
            raise ValueError('Unexpected source payload')
        RAW.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as stream:
            stream.write(data)
        record = dict(url=url, resolved_url=resolved, bytes=len(data), sha256=base.sha(path),
                      retrieved_utc=datetime.now(timezone.utc).isoformat())
        with receipt.open('x') as stream:
            stream.write(json.dumps(record, indent=2)+'\n')
    record = json.loads(receipt.read_text())
    if record['sha256'] != base.sha(path) or record['bytes'] != path.stat().st_size:
        raise ValueError('Source receipt mismatch')
    return record


def symbolic():
    u, v, e = sp.symbols('u v epsilon', real=True)
    x, y, f, b, h, t = [sp.Function(name)(u, v) for name in ('X0', 'Y0', 'F', 'B', 'H', 'T')]
    xx, yy, qq = x+e**2*b/2, y+e**2*h/2, e*f+e**3*t/6
    qeq = sp.expand(2*xx*sp.diff(qq, u, v)+sp.diff(xx, u)*sp.diff(qq, v)+sp.diff(xx, v)*sp.diff(qq, u))
    fuv = -(sp.diff(x, u)*sp.diff(f, v)+sp.diff(x, v)*sp.diff(f, u))/(2*x)
    cubic = sp.expand(qeq).coeff(e, 3)*6
    expected = (2*x*sp.diff(t, u, v)+sp.diff(x, u)*sp.diff(t, v)+sp.diff(x, v)*sp.diff(t, u)
                +3*((sp.diff(b, u)-sp.diff(x, u)*b/x)*sp.diff(f, v)
                    +(sp.diff(b, v)-sp.diff(x, v)*b/x)*sp.diff(f, u)))
    residuals = dict(cubic=sp.simplify(cubic.subs(sp.diff(f, u, v), fuv)-expected),
                     geometry_x=sp.simplify(sp.diff(sp.diff(xx, u, v)+sp.exp(2*yy), e, 2).subs(e, 0)
                                           -sp.diff(b, u, v)-2*sp.exp(2*y)*h),
                     geometry_y=sp.simplify(sp.diff(sp.diff(yy, u, v)+sp.diff(qq, u)*sp.diff(qq, v)/4, e, 2).subs(e, 0)
                                           -sp.diff(h, u, v)-sp.diff(f, u)*sp.diff(f, v)/2))
    z, zp, za, zb, zap, zbp, qa, qb, qap, qbp, qp = sp.symbols('z zp za zb zap zbp qa qb qap qbp qp')
    x0 = sp.exp(z)
    full_gravity = -2*(zap/2*x0*zb-zbp/2*x0*za+x0*(zap+zp*za)*zb/2-x0*(zbp+zp*zb)*za/2)
    residuals['boundary_gravity'] = sp.simplify(full_gravity+2*x0*(zap*zb-zbp*za))
    ca, cb, kaa, kab, kbb = sp.symbols('a b Kaa Kab Kbb', real=True)
    k = kaa*ca**2+2*kab*ca*cb+kbb*cb**2
    radial = sp.Matrix([-ca*k/4, -cb*k/4])
    residuals['radial_darboux_quadratic'] = sp.simplify(sp.trace(radial.jacobian((ca, cb)))+k)
    coefficient = sp.symbols('C', positive=True)
    j = sp.Matrix([[0, 1], [-1, 0]])
    residuals.update({f'inverse_scale_{a}{b}': value for (a, b), value in
                     zip(((0, 0), (0, 1), (1, 0), (1, 1)), list((coefficient*j).inv()-j.inv()/coefficient))})
    return dict(residuals={key: str(value) for key, value in residuals.items()},
                all_zero=all(value == 0 for value in residuals.values()),
                polarization='Diagonal identities determine symmetric multilinear derivatives by polarization; all pairs/triples included.')


@lru_cache(maxsize=1)
def normalizations():
    return tuple(canonical.normalization()['integrals'])


def profiles(s, leg):
    s = np.asarray(s)
    f, df = base.pulse(s)
    scale = normalizations()[leg]
    g, dg = (s-.25)*f/.3, f/.3+(s-.25)*df/.3
    return np.stack((f, -g/scale), axis=-1), np.stack((df, -dg/scale), axis=-1)


@lru_cache(maxsize=2)
def boundary_solution(leg):
    def rhs(s, state):
        derivative = profiles(s, leg)[1]
        return np.concatenate((state[3:], -np.array([derivative[0]**2, derivative[0]*derivative[1], derivative[1]**2])))
    solution = solve_ivp(rhs, (0, base.EXTENT), np.zeros(6), method='DOP853',
                         rtol=1e-12, atol=1e-14, max_step=.005, dense_output=True)
    if not solution.success:
        raise RuntimeError(solution.message)
    return solution


def boundary_jets(s, leg):
    data = boundary_solution(leg).sol(np.asarray(s)).T
    z = np.empty(data.shape[:-1]+(2, 2))
    dz = np.empty_like(z)
    z[..., 0, 0], z[..., 0, 1], z[..., 1, 0], z[..., 1, 1] = data[..., 0], data[..., 1], data[..., 1], data[..., 2]
    dz[..., 0, 0], dz[..., 0, 1], dz[..., 1, 0], dz[..., 1, 1] = data[..., 3], data[..., 4], data[..., 4], data[..., 5]
    return z, dz


def boundary_form(c, leg, order=128, quadratic=False):
    nodes, weights = leggauss(order)
    total = 0.
    c = np.asarray(c)
    for lo, hi in ((0., .1), (.1, .4), (.4, .5)):
        s, w = (lo+hi)/2+(hi-lo)*nodes/2, (hi-lo)*weights/2
        p, dp = profiles(s, leg)
        z, dz = boundary_jets(s, leg)
        zvar, dzvar = z@c, dz@c
        shift = np.einsum('i,nij,j->n', c, z, c)/2
        x0 = base.vacuum(s, 0)[0] if leg == 0 else base.vacuum(0, s)[0]
        zero = dp[:, 0]*p[:, 1]-dp[:, 1]*p[:, 0]
        correction = ((dp@c)*(zvar[:, 0]*p[:, 1]-zvar[:, 1]*p[:, 0])
                      -2*(dzvar[:, 0]*zvar[:, 1]-dzvar[:, 1]*zvar[:, 0]))
        integrand = x0*(shift*zero+correction) if quadratic else x0*np.exp(shift)*(zero+correction)
        total += float(w@integrand)
    return total


@lru_cache(maxsize=4)
def form_matrix(leg, order=128):
    aa = boundary_form((1., 0.), leg, order, True)
    bb = boundary_form((0., 1.), leg, order, True)
    ab = (boundary_form((1., 1.), leg, order, True)-aa-bb)/2
    return np.array([[aa, ab], [ab, bb]])


def canonical_input(d):
    result = np.array(d, dtype=float).copy()
    for leg in (0, 1):
        section = slice(2*leg, 2*leg+2)
        local = np.array(d[section])
        result[section] *= 1-local@form_matrix(leg)@local/4
    return result


def canonical_form_error(d, leg):
    d, k = np.array(d), form_matrix(leg)
    value = d@k@d
    c = d*(1-value/4)
    jacobian = np.eye(2)*(1-value/4)-np.outer(d, k@d)/2
    return boundary_form(c, leg)*np.linalg.det(jacobian)-1


def cell_values(field, h):
    middle = (field[1:, 1:]+field[:-1, 1:]+field[1:, :-1]+field[:-1, :-1])/4
    du = (field[1:, 1:]+field[1:, :-1]-field[:-1, 1:]-field[:-1, :-1])/(2*h)
    dv = (field[1:, 1:]+field[:-1, 1:]-field[1:, :-1]-field[:-1, :-1])/(2*h)
    return middle, du, dv


def integrate_cells(source, h, bottom, left):
    result = np.zeros((source.shape[0]+1, source.shape[1]+1)+source.shape[2:])
    result[1:, 1:] = h*h*np.cumsum(np.cumsum(source, axis=0), axis=1)
    return result+bottom[:, None]+left[None, :]


def forced_modes(source, n):
    h = base.EXTENT/n
    fields = np.zeros((n+1, n+1, source.shape[-1]))
    for i, j in base.diagonals(n):
        x, _, xu, xv = base.vacuum((i+.5)*h, (j+.5)*h)
        lower, east, north = fields[i, j], fields[i+1, j], fields[i, j+1]
        numerator = (east+north-lower-h/(4*x[:, None])*(xu[:, None]*(north-lower-east)+xv[:, None]*(east-lower-north))
                     +h*h*source[i, j])
        fields[i+1, j+1] = numerator/(1+h*(xu+xv)/(4*x))[:, None]
    return fields


def hierarchy(n):
    h = base.EXTENT/n
    nodes, centers = np.linspace(0, base.EXTENT, n+1), (np.arange(n)+.5)*h
    modes = canonical.propagate_modes(n, np.array(canonical.normalization()['transform']))
    _, fu, fv = cell_values(modes, h)
    ysource = np.stack([-(fu[..., i]*fv[..., j]+fu[..., j]*fv[..., i])/4 for i, j in PAIRS], axis=-1)
    boundaries_x, boundaries_y = [], []
    for leg in (0, 1):
        jets = boundary_jets(nodes, leg)[0]
        z = np.zeros((n+1, len(PAIRS)))
        for p, (i, j) in enumerate(PAIRS):
            if i//2 == j//2 == leg:
                z[:, p] = jets[:, i%2, j%2]
        x0 = base.vacuum(nodes, 0)[0] if leg == 0 else base.vacuum(0, nodes)[0]
        boundaries_x.append(x0[:, None]*z)
        boundaries_y.append(z/2)
    y2 = integrate_cells(ysource, h, *boundaries_y)
    x0, y0, xu, xv = base.vacuum(centers[:, None], centers[None, :])
    x2 = integrate_cells(-2*np.exp(2*y0)[..., None]*cell_values(y2, h)[0], h, *boundaries_x)
    xmiddle, x2u, x2v = cell_values(x2, h)
    reduced_u = x2u-xu[..., None]*xmiddle/x0[..., None]
    reduced_v = x2v-xv[..., None]*xmiddle/x0[..., None]
    source = np.empty((n, n, len(TRIPLES)))
    for index, (i, j, k) in enumerate(TRIPLES):
        source[..., index] = 0
        for pair, remaining in (((i, j), k), ((i, k), j), ((j, k), i)):
            position = PAIRS.index(tuple(sorted(pair)))
            source[..., index] -= (reduced_u[..., position]*fv[..., remaining]+reduced_v[..., position]*fu[..., remaining])/(2*x0)
    cubic = forced_modes(source, n)[-1, -1]
    corrected = cubic.copy()
    first = modes[-1, -1]
    for index, (i, j, k) in enumerate(TRIPLES):
        if i//2 == j//2 == k//2:
            matrix = form_matrix(i//2)
            corrected[index] -= .5*(first[i]*matrix[j%2, k%2]+first[j]*matrix[i%2, k%2]+first[k]*matrix[i%2, j%2])
    return dict(n=n, first=first.tolist(), geometry_x=x2[-1, -1].tolist(),
                raw_cubic=cubic.tolist(), canonical_cubic=corrected.tolist())


def boundary(nodes, c, leg):
    local = np.asarray(c)[2*leg:2*leg+2]
    def rhs(s, state):
        return state[1], -.5*(profiles(s, leg)[1]@local)**2
    solution = solve_ivp(rhs, (0, base.EXTENT), (np.log(2), (1 if leg == 0 else -1)/np.sqrt(2)),
                         method='DOP853', t_eval=nodes, rtol=1e-12, atol=1e-14, max_step=.005)
    if not solution.success:
        raise RuntimeError(solution.message)
    z = solution.y[0]
    return np.column_stack((np.exp(z), z/2, profiles(nodes, leg)[0]@local))


def nonlinear(n, c):
    h = base.EXTENT/n
    nodes = np.linspace(0, base.EXTENT, n+1)
    fields = np.zeros((n+1, n+1, 3))
    fields[:, 0], fields[0, :] = boundary(nodes, c, 0), boundary(nodes, c, 1)
    for i, j in base.diagonals(n):
        lower, east, north = fields[i, j], fields[i+1, j], fields[i, j+1]
        free = east+north-lower
        candidate = free.copy()
        for _ in range(25):
            middle = (lower+east+north+candidate)/4
            du, dv = (east+candidate-lower-north)/(2*h), (north+candidate-lower-east)/(2*h)
            if np.any(middle[:, 0] <= 0):
                raise ValueError('Lost positive X')
            rhs = np.column_stack((-np.exp(2*middle[:, 1]), -du[:, 2]*dv[:, 2]/4,
                   -(du[:, 0]*dv[:, 2]+dv[:, 0]*du[:, 2])/(2*middle[:, 0])))
            updated = free+h*h*rhs
            if np.max(abs(updated-candidate)) < 1e-13:
                candidate = updated
                break
            candidate = updated
        else:
            raise RuntimeError('Nonlinear fixed point did not converge')
        fields[i+1, j+1] = candidate
    return fields


def nonlinear_case(case):
    n, index, amplitude, corrected = case
    c = amplitude*np.array(DIRECTIONS[index])
    if corrected:
        c = canonical_input(c)
    fields = nonlinear(n, c)
    return dict(n=n, direction=index, amplitude=amplitude, corrected=corrected,
                input=c.tolist(), endpoint=fields[-1, -1].tolist(), min_x=float(fields[..., 0].min()))


def contract(values, direction):
    total = 0.
    for value, indices in zip(values, TRIPLES):
        multiplicity = math.factorial(3)
        for i in set(indices):
            multiplicity //= math.factorial(indices.count(i))
        total += value*multiplicity*np.prod([direction[i] for i in indices])
    return float(total)


def tolerance(value):
    return max(1e-5, .01*abs(value))


def calculate(workers):
    metadata, algebra = sources(), symbolic()
    matrices = [form_matrix(leg).tolist() for leg in (0, 1)]
    quadrature_error = max(float(np.max(abs(form_matrix(leg, 64)-form_matrix(leg)))) for leg in (0, 1))
    form_rows = [dict(leg=leg, direction=index, amplitude=a,
                     raw_error=boundary_form(a*np.array(d)[2*leg:2*leg+2], leg)-1,
                     corrected_error=canonical_form_error(a*np.array(d)[2*leg:2*leg+2], leg))
                 for index, d in enumerate(DIRECTIONS) for leg in (0, 1) for a in (.02, .01, .005)]
    cases = [(n, i, a, corrected) for corrected in (False, True)
             for n in ((128, 256, 512) if not corrected else (256, 512))
             for i in range(4) for a in (.02, .01, .005)]
    cases.append((128, 3, -.02, False))
    if workers == 1:
        hierarchies = list(map(hierarchy, (128, 256, 512)))
        rows = list(map(nonlinear_case, cases))
    else:
        with ProcessPoolExecutor(max_workers=workers) as executor:
            hierarchies = list(executor.map(hierarchy, (128, 256, 512)))
            rows = list(executor.map(nonlinear_case, cases))
    lookup = {(row['n'], row['direction'], row['amplitude'], row['corrected']): row for row in rows}
    comparisons = []
    for ref in hierarchies:
        n = ref['n']
        for corrected in (False, True):
            if corrected and n == 128:
                continue
            for index, direction in enumerate(DIRECTIONS):
                expected = contract(ref['canonical_cubic' if corrected else 'raw_cubic'], direction)
                for a in (.02, .01):
                    large = lookup[n, index, a, corrected]['endpoint'][2]
                    small = lookup[n, index, a/2, corrected]['endpoint'][2]
                    extracted = 8*(large-2*small)/a**3
                    comparisons.append(dict(n=n, direction=index, corrected=corrected, amplitude=a,
                                            expected=expected, extracted=extracted, error=abs(extracted-expected)))
    positive, negative = lookup[128, 3, .02, False], lookup[128, 3, -.02, False]
    parity = float(np.max(abs(np.array(positive['endpoint'])-np.array(negative['endpoint'])*[1, 1, -1])))
    fine = [row for row in comparisons if row['n'] == 512 and row['amplitude'] == .01]
    reference = {(r['n'], r['direction'], r['corrected'], r['amplitude']): r for r in comparisons}
    checks = dict(symbolic=algebra['all_zero'], quadrature=quadrature_error < 1e-7,
                  canonical_form=all(abs(row['corrected_error']) < 1e-5 for row in form_rows if row['amplitude'] == .005),
                  form_refinement=all(abs(form_rows[i+2]['corrected_error']) <= abs(form_rows[i]['corrected_error'])+1e-12 for i in range(0, len(form_rows), 3)),
                  cubic_refinement=all(abs(a-b) < tolerance(b) for key in ('raw_cubic', 'canonical_cubic')
                                       for a, b in zip(hierarchies[1][key], hierarchies[2][key])),
                  full_response=all(row['error'] < tolerance(row['expected']) for row in fine),
                  amplitude_refinement=all(row['error'] <= reference[row['n'], row['direction'], row['corrected'], .02]['error']+1e-5 for row in fine),
                  parity=parity < 1e-11, positive_x=min(row['min_x'] for row in rows) > 0)
    return dict(status='CLASSICAL_CUBIC_TENSOR_AND_CANONICAL_INPUT_NOT_QUANTUM_CORRELATOR',
                source=metadata, parent_sha256=PARENT_SHA, script_sha256=base.sha(Path(__file__)),
                protocol_sha256=base.sha(PROTOCOL), versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                requested_workers=workers, symbolic=algebra, pairs=PAIRS, triples=TRIPLES, directions=DIRECTIONS,
                boundary_quadratic_matrices=matrices, boundary_quadrature_error=quadrature_error, boundary_forms=form_rows,
                hierarchies=hierarchies, nonlinear=rows, comparisons=comparisons, parity_error=parity,
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Endpoint tensor in fixed anchored null chart, not a quantum four-point function.',
                             'Radial canonical coordinates are a specified local convention, not unique physical observables.',
                             'Selected canonical input subspace is not a proven closed output-mode subsystem.',
                             'No action-source mapping, quantum state or full boundary/gauge prescription yet.',
                             'No string derivative control, observation, entanglement witness or new-physics claim.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-source', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=16, choices=range(1, 33))
    args = parser.parse_args()
    sources(args.fetch_source)
    result = calculate(args.workers)
    # JSON canonicalization converts tuple metadata before the exact replay check.
    result = json.loads(json.dumps(result))
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Cubic report replay differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'boundary_quadratic_matrices', 'boundary_quadrature_error', 'hierarchies', 'comparisons')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Cubic gate failed; report retained')
