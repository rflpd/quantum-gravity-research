#!/usr/bin/env python3
"""Subtracted Cauchy representation of the compact scalar endpoint jets."""

from functools import lru_cache
import argparse
import json
from concurrent.futures import ProcessPoolExecutor

import mpmath as mp
import numpy as np

import holographic_bulk_compact_pair as pair

ward, join = pair.ward, pair.join
OUT = join.ROOT/'data/derived/holographic-bulk-compact-scalar-v2/report.json'


@lru_cache(maxsize=32)
def cauchy_rule(order):
    return np.polynomial.legendre.leggauss(order)


def cauchy_jets(center, width, order=96, bank=1):
    """Integrate j^(n)(s)/(s-center+i*width), n=0..4, with selected bank."""
    if width < 0 or bank not in (-1, 1) or order < 2:
        raise ValueError('Require nonnegative width, bank +/-1, order>=2')
    eps = bank*width
    endpoints = [.7, .85, 1., 1.15, 1.3]
    if .7 < center < 1.3:
        endpoints.append(center)
        if width > 0:
            scale = width
            while scale < 1.2:
                endpoints.extend((center-scale, center+scale))
                scale *= 2
    endpoints = np.unique(np.clip(endpoints, .7, 1.3))
    nodes, weights = cauchy_rule(order)
    lo, hi = endpoints[:-1], endpoints[1:]
    s = (lo[:, None]+(hi-lo)[:, None]*(nodes+1)/2).ravel()
    measure = ((hi-lo)[:, None]*weights/2).ravel()
    source = pair.bump_jet(s, 1., .3)
    at_center = pair.bump_jet(center, 1., .3)
    denominator = s-center+1j*eps
    integral = np.sum(measure[:, None]*(source-at_center)/denominator[:, None], axis=0)
    if np.any(at_center):
        if width == 0:
            logarithm = np.log(abs((1.3-center)/(.7-center)))-1j*bank*np.pi
        else:
            logarithm = np.log(complex(1.3-center, eps))-np.log(complex(.7-center, eps))
        integral += at_center*logarithm
    return integral


@lru_cache(maxsize=16)
def pole_terms(du=0, de=0):
    if du < 0 or de < 0 or du+de > 2:
        raise ValueError('Require nonnegative derivative orders with total<=2')
    terms = {(2, 3, 1): -1/16, (2, 3, -1): 1/16,
             (1, 4, 1): 3/16, (1, 4, -1): 3/16,
             (0, 5, 1): -3/16, (0, 5, -1): 3/16}
    for _ in range(du):
        following = {}
        for (n, p, branch), coefficient in terms.items():
            a, b = (n, p+2, branch), (n+1, p+1, branch)
            following[a] = following.get(a, 0)-p*coefficient/2
            following[b] = following.get(b, 0)+branch*coefficient/2
        terms = following
    for _ in range(de):
        terms = {(n+1, p, branch): -1j*c for (n, p, branch), c in terms.items()}
    return terms


DERIVATIVES = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def time_integrals(radius, width, order=96, bank=1):
    if radius < 0 or width < 0 or not np.isfinite(radius+width) or bank not in (-1, 1) or order < 2:
        raise ValueError('Require finite nonnegative radius,width, bank +/-1, order>=2')
    if radius < .35:
        s, weights = ward.legendre(max(128, 4*order), (.7, 1.3))
        w = s+1j*bank*width
        d = radius*radius-w*w
        source = weights*pair.bump_jet(s, 1., .3)[:, 0]
        values = (d**-3, -3*d**-4, 6j*w*d**-4, 12*d**-5,
                  -24j*w*d**-5, -6*d**-4-48*w*w*d**-5)
        return np.array([np.dot(source, v) for v in values])
    cauchy = {branch: cauchy_jets(branch*radius, width, order, bank) for branch in (-1, 1)}
    return np.array([sum(c*radius**(-p)*cauchy[branch][n]
                         for (n, p, branch), c in pole_terms(du, de).items())
                     for du, de in DERIVATIVES])


def external_rule(u, x, order):
    endpoints = [1.7, 1.8, 1.9, 2., 2.1, 2.2, 2.3]
    for radius in (0., .35, .7, .85, 1., 1.15, 1.3):
        if radius*radius >= u:
            displacement = np.sqrt(radius*radius-u)
            endpoints.extend((x-displacement, x+displacement))
    endpoints = np.unique(np.clip(endpoints, 1.7, 2.3))
    nodes, weights = cauchy_rule(order)
    lo, hi = endpoints[:-1], endpoints[1:]
    b = (lo[:, None]+(hi-lo)[:, None]*(nodes+1)/2).ravel()
    measure = ((hi-lo)[:, None]*weights/2).ravel()*pair.bump_jet(b, 2., .3)[:, 0]
    return b, measure


def phi_jet(u, width, x, source_order=64, panel_order=96, bank=1):
    if u < 0 or width < 0 or not np.isfinite(u+width+x) or bank not in (-1, 1):
        raise ValueError('Require u,width>=0 and bank +/-1')
    b, weights = external_rule(u, x, source_order)
    d = x-b
    radius = np.sqrt(u+d*d)
    values = np.array([time_integrals(float(r), width, panel_order, bank) for r in radius])
    phi, pu, pe, puu, pue, pee = weights@values
    px = np.dot(weights*2*d, values[:, 1])
    pux = np.dot(weights*2*d, values[:, 3])
    pex = np.dot(weights*2*d, values[:, 4])
    pxx = np.dot(weights, 2*values[:, 1]+4*d*d*values[:, 3])
    return np.array([phi, pu, pe, px, puu, pue, pux, pee, pex, pxx])


def plane_jet(z, width, x, source_order=64, panel_order=96, bank=1):
    if z <= 0:
        raise ValueError('Require positive depth for the covariant jet')
    p, pu, pe, px, puu, pue, pux, pee, pex, pxx = phi_jet(z*z, width, x, source_order, panel_order, bank)
    q = z**3*p
    gradient = np.array([1j*z**3*pe, 3*z*z*p+2*z**4*pu, z**3*px])
    hessian = np.array([[-z**3*pee, 1j*(3*z*z*pe+2*z**4*pue), 1j*z**3*pex],
                        [1j*(3*z*z*pe+2*z**4*pue), 6*z*p+14*z**3*pu+4*z**5*puu,
                         3*z*z*px+2*z**4*pux],
                        [1j*z**3*pex, 3*z*z*px+2*z**4*pux, z**3*pxx]])
    for i, sign in enumerate((-1, 1, 1)):
        hessian[i, 1] += gradient[i]/z
        hessian[1, i] += gradient[i]/z
        hessian[i, i] -= sign*(gradient[1]/z+q/z**2)
    return q, gradient, hessian


def precise_time_integrals(radius, width, dps=45):
    """Independent unsplit integrand, 45-digit adaptive time integration."""
    with mp.workdps(dps):
        r, e = mp.mpf(str(radius)), mp.mpf(str(width))
        def integrand(s, index):
            v = (s-1)/mp.mpf('.3')
            if abs(v) >= 1:
                return mp.mpc(0)
            weight = mp.exp(1-1/(1-v*v))
            w = s+1j*e
            d = r*r-w*w
            values = (d**-3, -3*d**-4, 6j*w*d**-4, 12*d**-5,
                      -24j*w*d**-5, -6*d**-4-48*w*w*d**-5)
            return weight*values[index]
        points = sorted(set([mp.mpf('.7'), mp.mpf('1.3')]
                            +[v for v in (r-4*e, r-e, r, r+e, r+4*e) if mp.mpf('.7') < v < mp.mpf('1.3')]))
        return np.array([complex(mp.quad(lambda s: integrand(s, index), points)) for index in range(6)])


def sample(task):
    u, e, x, source_order, panel_order = task
    value = phi_jet(u, e, x, source_order, panel_order)
    residual = value[7]+12*value[1]+4*u*value[4]+value[9]
    return dict(u=u, width=e, x=x, source_order=source_order, panel_order=panel_order,
                jet=pair.pack(value), normalized_trace=float(abs(residual)/max(np.linalg.norm(value), 1e-14)))


def make_report(workers):
    tasks = [(0., e, 1., 64, 96) for e in (.1, .01, .001, .00001, 0.)]
    tasks += [(u, e, 1., 64, 96) for u, e in ((.01, .001), (.0001, .00001))]
    tasks += [(0., 0., 2., 64, 96), (0., 0., 1.2, 64, 96)]
    tasks += [(0., 0., 1., 96, 96), (0., 0., 1., 64, 128),
              (.01, .001, 1., 96, 96), (.01, .001, 1., 64, 128),
              (.0001, .00001, 1., 96, 96), (0., 0., 1.2, 96, 96)]
    rows = []
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for row in pool.map(sample, tasks):
            rows.append(row)
            print(f'u={row["u"]} e={row["width"]} x={row["x"]} '
                  f'orders={row["source_order"]},{row["panel_order"]}', flush=True)
    delta = lambda a, b: float(np.linalg.norm(pair.unpack(rows[a]['jet'])-pair.unpack(rows[b]['jet']))
                               /max(np.linalg.norm(pair.unpack(rows[b]['jet'])), 1e-14))
    refinements = dict(endpoint_source=delta(4, 9), endpoint_panels=delta(4, 10),
                       finite_source=delta(5, 11), finite_panels=delta(5, 12),
                       joint_source=delta(6, 13), displaced_source=delta(8, 14))
    precise = []
    for r, e in ((.2, .05), (.9, .05), (1.05, .002)):
        expected = precise_time_integrals(r, e)
        for order in (32, 96):
            value = time_integrals(r, e, order)
            precise.append(dict(radius=r, width=e, panel_order=order, actual=pair.pack(value),
                                independent=pair.pack(expected),
                                relative_error=float(np.linalg.norm(value-expected)/np.linalg.norm(expected)),
                                component_relative_errors=(np.abs(value-expected)/np.maximum(np.abs(expected), 1e-14)).tolist()))
    expected55 = precise_time_integrals(1.05, .002, 55)
    precision_check = float(np.linalg.norm(expected55-pair.unpack(precise[-1]['independent']))/np.linalg.norm(expected55))
    advanced, banks = [], []
    for z, x in ((.8, 1.6), (.9, 2.)):
        lower = plane_jet(z, 0., x, 64, 96)
        upper = plane_jet(z, 0., x, 64, 96, -1)
        exact = pair.plane_jet((0., z, x), 768)
        errors = [float(np.linalg.norm(-2*v.imag-w)/max(np.linalg.norm(w), 1e-14)) for v, w in zip(lower, exact)]
        conjugation = [float(np.linalg.norm(v.conj()-w)/max(np.linalg.norm(v), 1e-14)) for v, w in zip(lower, upper)]
        advanced.append(dict(z=z, x=x, component_relative_errors=errors))
        banks.append(dict(z=z, x=x, component_relative_errors=conjugation))
    field_at_endpoint = pair.unpack(rows[9]['jet'])[0]
    endpoint_changes = [delta(index, 4) for index in range(4)]
    gates = dict(independent_unsplit_integrals=all(r['relative_error'] < 1e-8
                     and max(r['component_relative_errors']) < 1e-8 for r in precise if r['panel_order']==96),
                 coarse_failure_retained=any(r['relative_error'] > 1e-4 for r in precise if r['panel_order']==32),
                 independent_precision=precision_check < 1e-12,
                 independent_source_panel_refinements=all(v < 1e-6 for v in refinements.values()),
                 auxiliary_scalar_equation=all(r['normalized_trace'] < 1e-8 for r in rows),
                 exact_advanced_discontinuity=all(max(r['component_relative_errors']) < 1e-8 for r in advanced),
                 bank_conjugation=all(max(r['component_relative_errors']) < 1e-8 for r in banks),
                 endpoint_antisymmetry=bool(abs(field_at_endpoint.real) < 1e-10),
                 endpoint_nonzero=bool(abs(field_at_endpoint.imag) > 1e-3),
                 endpoint_changes_decrease=all(b < a for a, b in zip(endpoint_changes, endpoint_changes[1:])))
    paths = ['scripts/holographic_bulk_compact_scalar.py', 'tests/test_holographic_bulk_compact_scalar.py',
             'docs/holographic_bulk_compact_scalar_protocol_20261004.md',
             'docs/holographic_bulk_compact_scalar_next_20261004.md',
             'scripts/holographic_bulk_compact_pair.py', 'scripts/holographic_report_replay.py',
             'scripts/holographic_bulk_fold.py', 'scripts/holographic_bulk_global.py',
             'scripts/holographic_bulk_join.py', 'scripts/holographic_bulk_ward.py',
             'data/derived/holographic-bulk-compact-scalar-v1/report.json',
             'data/derived/holographic-bulk-compact-scalar-v1/source_snapshot.py',
             'data/derived/holographic-bulk-compact-scalar-v1/tests_snapshot.py']
    return dict(schema='holographic-bulk-compact-scalar-v2', samples=rows, refinements=refinements,
                external_source_rule='Gauss per event-aligned spatial panel; source_order is per-panel order',
                independent_integrals=precise, precision_check=precision_check,
                advanced=advanced, banks=banks, endpoint_changes=endpoint_changes,
                gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: join.sha(join.ROOT/p) for p in paths}, primary_sources=join.exchange.sources(),
                mathematical_reference=dict(url='https://dlmf.nist.gov/1.4.E24', retrieved='2026-10-04',
                    scope='Principal-value definition only; the uniform estimate is derived locally.'),
                scope=dict(compact_external_scalar=True, auxiliary_dimension_three=True,
                           endpoint_bank_jets=True, actual_preparation_changed=False,
                           cap_bilinear_integrated=False, original_common_limit_proved=False,
                           full_modular_integral=False, selected_diagram=False, full_order_G=False,
                           new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--u', type=float, default=.01)
    parser.add_argument('--width', type=float, default=.001)
    parser.add_argument('--x', type=float, default=1.)
    parser.add_argument('--source-order', type=int, default=64)
    parser.add_argument('--panel-order', type=int, default=96)
    parser.add_argument('--precise', action='store_true')
    parser.add_argument('--workers', type=int, default=8)
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.source_order < 2 or args.panel_order < 2 or not 1 <= args.workers <= 32:
        parser.error('Require orders>=2 and workers in[1,32]')
    if args.report or args.verify:
        report = make_report(args.workers)
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        pair.verify_compact_report(json.loads(payload), report)
        if args.verify:
            pair.verify_compact_report(json.loads(OUT.read_text()), report)
            print('Compact scalar endpoint replay passed')
        else:
            OUT.parent.mkdir(parents=True, exist_ok=True)
            with OUT.open('x') as handle:
                handle.write(payload)
            print(OUT)
        print(json.dumps(report['gates'], indent=2))
        if not report['all_gates_pass']:
            raise SystemExit('Scalar endpoint gate failed; report retained')
        return
    if args.precise:
        rows = []
        for r, e in ((.2, .05), (.9, .05), (1.05, .002)):
            actual = time_integrals(r, e, args.panel_order)
            expected = precise_time_integrals(r, e)
            rows.append(dict(radius=r, width=e, actual=pair.pack(actual), independent=pair.pack(expected),
                             relative_error=float(np.linalg.norm(actual-expected)/np.linalg.norm(expected))))
        print(json.dumps(rows, indent=2))
    else:
        value = phi_jet(args.u, args.width, args.x, args.source_order, args.panel_order)
        print(json.dumps(dict(jet=pair.pack(value), kg_residual=pair.pack(value[7]+12*value[1]
                              +4*args.u*value[4]+value[9])), indent=2))


if __name__ == '__main__':
    main()
