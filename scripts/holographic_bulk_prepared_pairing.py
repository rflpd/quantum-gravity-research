#!/usr/bin/env python3
"""Actual distinct-source initial Einstein current and boundary pairing."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import product
import json

import mpmath as mp
import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_compact_pair as probe
import holographic_bulk_join as prepared
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-prepared-pairing-v1/report.json'
BOX = ((.65, 1.05), (1.8, 2.2))
FACTOR = -4.5/(16*np.pi)
ETA = np.array([-1., 1., 1.])


@lru_cache(maxsize=1)
def prepared_functions():
    u, v, ch, sh = sp.symbols('u v ch sh', real=True)
    a = u*ch+sp.I*v*sh
    w = u*u+v*v-1
    f = (2*a*a+w)/(16*(a*a-w)**sp.Rational(5, 2))
    derivatives = {}
    for degree in range(4):
        for nv in range(degree+1):
            if nv % 2 == 0:
                derivatives[degree-nv, nv] = sp.lambdify((u, ch, sh),
                    2*sp.diff(f, u, degree-nv, v, nv).subs(v, 0), 'numpy')
    t, z, x = coords = sp.symbols('t z x', real=True)
    maps = (sp.sqrt(2)*(1+z*z+x*x-t*t)/(2*z)+x/z, t/z)
    expressions = []
    for degree in (1, 2, 3):
        expressions.extend(sp.diff(m, *(coords[i] for i in inds)).subs(t, 0)
            for m in maps for inds in product(range(3), repeat=degree))
    geometry = sp.lambdify((z, x), expressions, 'numpy')
    return derivatives, geometry


def pullback(value, first, second, third, jac, hess, cubic):
    gradient = np.einsum('...a,...ai->...i', first, jac)
    hessian = (np.einsum('...ab,...ai,...bj->...ij', second, jac, jac)
               +np.einsum('...a,...aij->...ij', first, hess))
    thirds = np.einsum('...abc,...ai,...bj,...ck->...ijk', third, jac, jac, jac)
    mixed = np.einsum('...ab,...aij,...bk->...ijk', second, hess, jac)
    thirds += mixed+np.swapaxes(mixed, -1, -2)+np.swapaxes(mixed, -1, -3)
    thirds += np.einsum('...a,...aijk->...ijk', first, cubic)
    return value, gradient, hessian, thirds


def prepared_jets(z, x, order=64):
    z, x = np.broadcast_arrays(np.asarray(z), np.asarray(x))
    if np.any(z <= 0) or np.any(~np.isfinite(z+x)):
        raise ValueError('Require finite coordinates at positive depth')
    derivatives, geometry = prepared_functions()
    ch, sh, weights = prepared.source_nodes(order)
    u = (np.sqrt(2)*(1+z*z+x*x)/2+x)/z
    data = {}
    for degree in range(4):
        tensor = np.zeros(z.shape+(2,)*degree)
        for inds in product(range(2), repeat=degree):
            nv = sum(inds)
            if nv % 2 == 0:
                tensor[(Ellipsis,)+inds] = np.sum(weights*derivatives[degree-nv, nv](
                    u[..., None], ch, sh), axis=-1).real
        data[degree] = tensor
    raw = geometry(z, x)
    arrays, start = [], 0
    for degree in (1, 2, 3):
        count = 2*3**degree
        arr = np.stack([np.broadcast_to(v, z.shape) for v in raw[start:start+count]], axis=-1)
        arrays.append(arr.reshape(z.shape+(2,)+(3,)*degree))
        start += count
    return pullback(*(data[i] for i in range(4)), *arrays)


@lru_cache(maxsize=1)
def bump_fifth():
    u = sp.Symbol('u')
    p = sp.Integer(1)
    for _ in range(5):
        p = sp.factor(sp.diff(p, u)-2*u*p/(1-u*u)**2)
    return sp.lambdify(u, p, 'numpy')


def probe_jets(z, x, order=256, time=0.):
    z, x, time = np.broadcast_arrays(np.asarray(z), np.asarray(x), np.asarray(time))
    if np.any(z <= 0) or np.any(~np.isfinite(z+x+time)):
        raise ValueError('Require finite coordinates at positive depth')
    b, weights = probe.source_rule(order)
    d, zz = x[..., None]-b, z[..., None]
    r = np.sqrt(zz*zz+d*d)
    jets = np.concatenate((probe.bump_jet(time[..., None]+r, 1., .3),
                            np.zeros(r.shape+(1,))), axis=-1)
    u = (time[..., None]+r-1)/.3
    mask = np.abs(u) < 1
    jets[..., 5][mask] = np.exp(1-1/(1-u[mask]**2))*bump_fifth()(u[mask])/.3**5

    def term(dt, dr):
        coeff = {(2, 3): 1, (1, 4): -3, (0, 5): 3}
        for _ in range(dr):
            following = {}
            for (n, power), c in coeff.items():
                following[n+1, power] = following.get((n+1, power), 0)+c
                following[n, power+1] = following.get((n, power+1), 0)-power*c
            coeff = following
        return sum(c*jets[..., n+dt]/r**power for (n, power), c in coeff.items())

    data = []
    for degree in range(4):
        tensor = np.zeros(r.shape+(2,)*degree)
        for inds in product(range(2), repeat=degree):
            dr = sum(inds)
            tensor[(Ellipsis,)+inds] = term(degree-dr, dr)
        data.append(tensor)
    jac, hess, cubic = (np.zeros(r.shape+(2,)+(3,)*degree) for degree in (1, 2, 3))
    jac[..., 0, 0] = 1
    direction = [np.zeros_like(r), np.broadcast_to(zz/r, r.shape), d/r]
    for i in (1, 2):
        jac[..., 1, i] = direction[i]
        for j in (1, 2):
            hess[..., 1, i, j] = ((i == j)-direction[i]*direction[j])/r
            for k in (1, 2):
                cubic[..., 1, i, j, k] = (3*direction[i]*direction[j]*direction[k]
                    -(i == j)*direction[k]-(i == k)*direction[j]-(j == k)*direction[i])/r**2
    v, g, h, third = pullback(*data, jac, hess, cubic)
    amplitude = [zz**3, 3*zz**2, 6*zz, 6*np.ones_like(zz)]
    out = [amplitude[0]*v, np.zeros_like(g), np.zeros_like(h), np.zeros_like(third)]
    for i in range(3):
        out[1][..., i] = amplitude[0]*g[..., i]+(i == 1)*amplitude[1]*v
        for j in range(3):
            out[2][..., i, j] = (amplitude[0]*h[..., i, j]+amplitude[1]*(
                (i == 1)*g[..., j]+(j == 1)*g[..., i])+(i == j == 1)*amplitude[2]*v)
            for k in range(3):
                out[3][..., i, j, k] = (amplitude[0]*third[..., i, j, k]
                    +amplitude[1]*((i == 1)*h[..., j, k]+(j == 1)*h[..., i, k]+(k == 1)*h[..., i, j])
                    +amplitude[2]*((i == j == 1)*g[..., k]+(i == k == 1)*g[..., j]+(j == k == 1)*g[..., i])
                    +(i == j == k == 1)*amplitude[3]*v)
    return tuple(-np.pi/8*np.einsum('s,...s->...', weights, a) if degree == 0 else
        -np.pi/8*np.tensordot(a, weights, axes=([-degree-1], [0])) for degree, a in enumerate(out))


def geometry(z):
    inv = z[..., None]**2*ETA
    gamma = np.zeros(z.shape+(3, 3, 3))
    for k, i, j in product(range(3), repeat=3):
        gamma[..., k, i, j] = (-(k == i)*(j == 1)-(k == j)*(i == 1)
                               +(i == j)*(k == 1)*ETA[i])/z
    return inv, gamma


def descendant(z, jets):
    v, g, h, third = jets
    inv, gamma = geometry(z)
    metric = np.eye(3)/inv[..., :, None]
    a = h-np.einsum('...kij,...k->...ij', gamma, g)-metric*v[..., None, None]
    da = third-np.einsum('...kij,...dk->...dij', gamma, h)-metric[..., None, :, :]*g[..., :, None, None]
    da[..., 1, :, :] += (np.einsum('...kij,...k->...ij', gamma, g)+2*metric*v[..., None, None])/z[..., None, None]
    da -= np.einsum('...kdi,...kj->...dij', gamma, a)+np.einsum('...kdj,...ik->...dij', gamma, a)
    return a, da


def local(z, x, probe_order=256, prepared_order=64):
    z, x = np.broadcast_arrays(np.asarray(z), np.asarray(x))
    a, da = descendant(z, prepared_jets(z, x, prepared_order))
    b, db = descendant(z, probe_jets(z, x, probe_order))
    inv, _ = geometry(z)

    def p(a, db):
        return sum(inv[..., 0]*inv[..., i]*inv[..., j]*(
            a[..., i, j]*db[..., j, 0, i]-a[..., i, j]*db[..., 0, i, j]/2
            -a[..., 0, i]*db[..., i, j, j]/2-a[..., i, i]*db[..., j, 0, j]/2
            +a[..., i, i]*db[..., 0, j, j]/2) for i, j in product(range(3), repeat=2))

    full = p(a, db)-p(b, da)
    raw = sum(inv[..., 0]*inv[..., i]*inv[..., j]*(a[..., i, j]*db[..., 0, i, j]
              -b[..., i, j]*da[..., 0, i, j]) for i, j in product(range(3), repeat=2))
    div = sum(inv[..., 0]*inv[..., i]*inv[..., j]*(da[..., i, i, j]*b[..., 0, j]
              +a[..., i, j]*db[..., i, 0, j]-db[..., i, i, j]*a[..., 0, j]
              -b[..., i, j]*da[..., i, 0, j]) for i, j in product(range(3), repeat=2))
    s = np.einsum('...df,...af->...da', a*inv[..., :, None]*inv[..., None, :], b*inv[..., :, None])
    s -= np.einsum('...df,...af->...da', b*inv[..., :, None]*inv[..., None, :], a*inv[..., :, None])
    scale = np.maximum(np.maximum(abs(full), abs(raw)/2), 1e-24)
    residuals = dict(raw=float(np.max(abs(full-raw/2)/scale)),
                     divergence=float(np.max(abs(full-div/2)/scale)))
    for name, tensor, derivative in (('prepared', a, da), ('probe', b, db)):
        norm = np.maximum(np.max(abs(tensor), axis=(-2, -1)), 1e-24)
        dnorm = np.maximum(np.max(abs(derivative), axis=(-3, -2, -1)), 1e-24)
        residuals[name+'_trace'] = float(np.max(abs(np.einsum('...i,...ii->...', inv, tensor))/norm))
        residuals[name+'_divergence'] = float(np.max(abs(np.einsum('...i,...iij->...j', inv, derivative))/dnorm[..., None]))
        residuals[name+'_codazzi'] = float(np.max(abs(derivative-np.swapaxes(derivative, -2, -3))/dnorm[..., None, None, None]))
    return dict(density=FACTOR*full/z**3, flux=FACTOR*s[..., :, 0]/(2*z[..., None]**3), residuals=residuals)


def flux(z, x, probe_order, prepared_order):
    z, x = np.broadcast_arrays(np.asarray(z), np.asarray(x))
    a = descendant(z, prepared_jets(z, x, prepared_order))[0]
    b = probe.plane_jet((np.zeros_like(z), z, x), probe_order)[2]
    inv, _ = geometry(z)
    return FACTOR/(2*z[..., None]**3)*np.stack([sum(inv[..., i]*inv[..., 0]*inv[..., j]*(
        a[..., i, j]*b[..., 0, j]-b[..., i, j]*a[..., 0, j]) for j in range(3)) for i in range(3)], axis=-1)


def integral(config):
    order, probe_order, prepared_order = config
    zn, zw = prepared.surface.quadrature(order, BOX[0])
    xn, xw = prepared.surface.quadrature(order, BOX[1])
    volume, residuals = 0., {}
    for z, weight in zip(zn, zw):
        row = local(np.full_like(xn, z), xn, probe_order, prepared_order)
        volume += weight*np.dot(xw, row['density'])
        for key, value in row['residuals'].items():
            residuals[key] = max(residuals.get(key, 0), value)
    faces = {}
    for side in (0, 1):
        faces['z'+str(side)] = float((2*side-1)*np.dot(xw, flux(np.full_like(xn, BOX[0][side]), xn, probe_order, prepared_order)[:, 1]))
        faces['x'+str(side)] = float((2*side-1)*np.dot(zw, flux(zn, np.full_like(zn, BOX[1][side]), probe_order, prepared_order)[:, 2]))
    boundary = sum(faces.values())
    scale = max(abs(volume), abs(boundary), 1e-24)
    return dict(config=list(config), volume=float(volume), faces=faces, boundary=boundary,
                relative_error=float(abs(volume-boundary)/scale), residuals=residuals)


def boundary_case(config):
    epsilon, order, probe_order, prepared_order = config
    xn, xw = prepared.surface.quadrature(order, (0., 4.))
    values = flux(np.full_like(xn, epsilon), xn, probe_order, prepared_order)[:, 1]
    answer = -float(np.dot(xw, values))
    return dict(config=list(config), boundary=answer, absolute_integral=float(np.dot(xw, abs(values))),
                scaled=answer/epsilon**6)


def relative(a, b):
    return abs(a-b)/max(abs(a), abs(b), 1e-24)


def controls():
    rows = []
    for z, x in ((.8, 1.9), (1., 2.1), (.3, 1.1)):
        pj, qj = prepared_jets(np.asarray(z), np.asarray(x)), probe_jets(np.asarray(z), np.asarray(x))
        r, y = np.sqrt(z*z+x*x)/z, np.log(z*z+x*x)/2
        pold, gradold, hold = prepared.source_hessian(0., r, y)
        _, jac = probe.plane_coordinates((0., r, y))
        ji = np.linalg.inv(jac)
        pa = descendant(np.asarray(z), pj)[0]
        qa = descendant(np.asarray(z), qj)[0]
        qold, qgrad, qh = probe.plane_jet((0., z, x), 256)
        rows.append(dict(point=[z, x], prepared_value=relative(pj[0], pold.real),
            prepared_gradient=float(np.linalg.norm(pj[1]-ji.T@gradold.real)/max(np.linalg.norm(pj[1]), 1e-24)),
            prepared_hessian=float(np.linalg.norm(pa-ji.T@hold.real@ji)/max(np.linalg.norm(pa), 1e-24)),
            probe_value=relative(qj[0], qold), probe_gradient=float(np.linalg.norm(qj[1]-qgrad)/max(np.linalg.norm(qgrad), 1e-24)),
            probe_hessian=float(np.linalg.norm(qa-qh)/max(np.linalg.norm(qh), 1e-24))))
    return rows


def third_controls():
    rows = []
    with mp.workdps(40):
        point = tuple(map(mp.mpf, ('0', '.8', '1.9')))
        ch, sh, weights = prepared.source_nodes(64)
        source = [tuple(mp.mpf(str(v)) for v in values) for values in zip(ch, sh, weights)]
        bs, ws = probe.source_rule(256)
        probe_source = [(mp.mpf(str(b)), mp.mpf(str(w))) for b, w in zip(bs, ws)]

        def f(t, z, x):
            u, v = (mp.sqrt(2)*(1+z*z+x*x-t*t)/2+x)/z, t/z
            w = u*u+v*v-1
            return sum(weight*sum((2*(u*c+sign*1j*v*s)**2+w)
                /(16*((u*c+sign*1j*v*s)**2-w)**mp.mpf('2.5'))
                for sign in (-1, 1)) for c, s, weight in source).real

        def q(t, z, x):
            result = mp.mpf(0)
            width = mp.mpf('.3')
            for b, weight in probe_source:
                r = mp.sqrt(z*z+(x-b)**2)
                u = (t+r-1)/width
                if abs(u) >= 1:
                    continue
                base = mp.exp(1-1/(1-u*u))
                dlog = -2*u/(1-u*u)**2
                ddlog = -2/(1-u*u)**2-8*u*u/(1-u*u)**3
                result += weight*base*((dlog*dlog+ddlog)/(width**2*r**3)
                                         -3*dlog/(width*r**4)+3/r**5)
            return -mp.pi*z**3*result/8

        for name, function, jet in (('prepared', f, prepared_jets(np.asarray(.8), np.asarray(1.9))),
                                     ('probe', q, probe_jets(np.asarray(.8), np.asarray(1.9)))):
            for indices, orders in (((0, 0, 1), (2, 1, 0)), ((1, 2, 2), (0, 1, 2))):
                expected = float(mp.diff(function, point, orders))
                actual = float(jet[3][indices])
                rows.append(dict(field=name, indices=list(indices), actual=actual, independent=expected,
                                 relative_error=relative(actual, expected)))
    return rows


def make_report(workers=6):
    if not 1 <= workers <= 32:
        raise ValueError('Require 1 to 32 workers')
    configs = [(n, 256, 64) for n in (24, 40, 64)]+[(64, 384, 96)]
    edges = [(e, 256, 512, 64) for e in (.2, .1, .05, .025)]
    edges += [(e, 384, 512, 64) for e in (.2, .1, .05, .025)]
    edges += [(e, 384, 768, 96) for e in (.2, .1, .05, .025)]
    with ProcessPoolExecutor(max_workers=min(workers, 16)) as pool:
        jobs = [pool.submit(integral, c) for c in configs]
        edge_jobs = [pool.submit(boundary_case, c) for c in edges]
        rows, boundary = [j.result() for j in jobs], [j.result() for j in edge_jobs]
    scale = max(abs(rows[-1]['volume']), abs(rows[-1]['boundary']), 1e-24)
    refinement = {name: max(abs(rows[i][key]-rows[j][key])/scale for key in ('volume', 'boundary'))
                  for name, i, j in (('quadrature', 1, 2), ('source', 2, 3))}
    edge_refinement = [dict(epsilon=boundary[i]['config'][0],
        quadrature=relative(boundary[i]['boundary'], boundary[i+4]['boundary']),
        source=relative(boundary[i+4]['boundary'], boundary[i+8]['boundary'])) for i in range(4)]
    checks, thirds = controls(), third_controls()
    gates = dict(old_jet_match=all(v < 1e-9 for row in checks for k, v in row.items() if k != 'point'),
        independent_third_jets=max(r['relative_error'] for r in thirds) < 1e-7,
        local_identities=max(v for row in rows for v in row['residuals'].values()) < 1e-9,
        finite_pairing=rows[-1]['relative_error'] < 1e-6,
        refinement=max(refinement.values()) < 1e-6,
        nonzero_finite_pairing=abs(rows[-1]['volume']) > 1e-12,
        boundary_refinement=all(max(r['quadrature'], r['source']) < 1e-5 for r in edge_refinement))
    paths = ['scripts/holographic_bulk_prepared_pairing.py', 'tests/test_holographic_bulk_prepared_pairing.py',
        'docs/holographic_bulk_prepared_pairing_protocol_20261004.md', 'scripts/holographic_bulk_join.py',
        'scripts/holographic_bulk_compact_pair.py', 'scripts/holographic_bulk_ward.py',
        'scripts/holographic_report_replay.py', 'docs/holographic_bulk_metric_boundary_results_20261004.md',
        'docs/holographic_bulk_physical_action_review_20261004.md', 'docs/holographic_bulk_ward_review_20261004.md']
    return dict(schema='holographic-bulk-prepared-pairing-v1', box=[list(b) for b in BOX], checks=checks, third_controls=thirds, rows=rows,
        boundary=boundary, refinement=refinement, boundary_refinement=edge_refinement,
        gates=gates, all_gates_pass=all(gates.values()), provenance={p: sha(ROOT/p) for p in paths},
        normalization='Ordered state-variation/probe pairing divided by G; k_E*k_R/G^2=-9/2',
        scope=dict(actual_distinct_sources=True, finite_bare_initial_pairing=True,
            full_slice_limit_requires_analytic_review=True, original_double_integral=False,
            physical_operator_identified=False, selected_entropy=False, full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=6)
    args = parser.parse_args()
    report = make_report(args.workers)
    payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full distinct-source prepared pairing replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()
