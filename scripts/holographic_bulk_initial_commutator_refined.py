#!/usr/bin/env python3
"""Light-cone panels and extended-precision source coefficients; retain failed v1."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from scipy.fft import ifft

import holographic_bulk_initial_commutator as base

ROOT = base.ROOT
OUT = ROOT/'data/derived/holographic-bulk-initial-commutator-v2/report.json'
TIMES = (.7, .8, .9, 1., 1.1, 1.2, 1.3)
CUTOFFS = (512, 1024, 2048, 3072)
CONFIGURATIONS = ((32768, 768), (65536, 512), (65536, 768))


def density(time, source_order):
    time = np.asarray(time, dtype=np.longdouble)
    if np.any(~np.isfinite(time)):
        raise ValueError('Require finite global times')
    lo, hi = base.boundary_map(.7, 2.3)[0], base.boundary_map(1.3, 1.7)[0]
    result = np.zeros_like(time)
    mask = (time > lo) & (time < hi)
    if not np.any(mask):
        return result
    b, weights = base.probe.source_rule(source_order)
    b, weights = b.astype(np.longdouble), weights.astype(np.longdouble)
    cot = 1/np.tan(time[mask, None])
    s = (1+b*b)/(np.sqrt(cot*cot+1+b*b)+cot)
    d = (1+(s+b)**2)*(1+(s-b)**2)
    u = (s-1)/np.longdouble('.3')
    bump = np.zeros_like(s)
    interior = abs(u) < 1
    bump[interior] = np.exp(1-1/(1-u[interior]**2))
    result[mask] = np.sum(weights*4*bump/(np.sqrt(d)*(1+s*s+b*b)), axis=-1)
    return result


@lru_cache(maxsize=4)
def moments(time_order, source_order):
    if time_order < 2*(3+2*CUTOFFS[-1]):
        raise ValueError('Unresolved frequency grid')
    pi = np.arccos(np.longdouble(-1))
    times = 2*pi*np.arange(time_order, dtype=np.longdouble)/time_order
    values = np.zeros(time_order, dtype=np.longdouble)
    for start in range(0, time_order, 128):
        values[start:start+128] = density(times[start:start+128], source_order)
    return np.asarray((2*pi*ifft(values))[3+2*np.arange(CUTOFFS[-1]+1)], dtype=complex)


def angular_breaks(r, b):
    points = [0., 2*np.pi]
    for s in TIMES:
        c, d = b*b-s*s-1, -2*b
        amplitude = np.hypot(c, d)
        value = -(1+b*b-s*s)*np.sqrt(1+r*r)/(r*amplitude)
        if abs(value) < 1:
            phase, root = np.arctan2(d, c), np.arccos(value)
            points.extend(((phase-root) % (2*np.pi), (phase+root) % (2*np.pi)))
    return np.array(sorted(set(points)))


def b_breaks(r):
    points = [1.7, 2.3]
    for s in TIMES:
        square = s*s+2*r*s-1
        if square > 0 and 1.7 < np.sqrt(square) < 2.3:
            points.append(np.sqrt(square))
    return np.array(sorted(set(points)))


def single_source_average(r, b, order=64):
    breaks = angular_breaks(r, b)
    node, weight = np.polynomial.legendre.leggauss(order)
    angles, weights = [], []
    root = np.sqrt(1+r*r)
    for lo, hi in zip(breaks[:-1], breaks[1:]):
        mid = (lo+hi)/2
        z, x = 1/(root+r*np.cos(mid)), r*np.sin(mid)/(root+r*np.cos(mid))
        if not .7 < np.hypot(z, x-b) < 1.3:
            continue
        angles.extend((lo+(hi-lo)*(node+1)/2).tolist())
        weights.extend(((hi-lo)*weight/(4*np.pi)).tolist())
    if not angles:
        return np.zeros(11)
    angle, weights = np.array(angles), np.array(weights)
    c, s = np.cos(angle), np.sin(angle)
    d = root+r*c
    jac = np.zeros((len(angle), 3, 3))
    jac[:, 0, 1] = root/d
    jac[:, 1, 0] = r*s/d**2
    jac[:, 1, 2] = -(r/root+c)/d**2
    jac[:, 2, 0] = r*c/d+r*r*s*s/d**2
    jac[:, 2, 2] = s/(root*d**2)
    original = base.probe.source_rule
    try:
        base.probe.source_rule = lambda _: (np.array([b]), np.array([1.]))
        value, grad, h = base.probe.plane_jet((np.zeros_like(d), 1/d, r*s/d))
    finally:
        base.probe.source_rule = original
    transformed = np.einsum('nai,nab,nbj->nij', jac, h, jac)
    dt = np.einsum('na,na->n', jac[:, :, 1], grad)
    return np.concatenate(([weights@value, weights@dt],
                           np.einsum('n,nij->ij', weights, transformed).ravel()))


def exact_initial(r, angular_order=64, source_order=128):
    node, weight = np.polynomial.legendre.leggauss(source_order)
    result = np.zeros(11)
    breaks = b_breaks(r)
    for lo, hi in zip(breaks[:-1], breaks[1:]):
        b = lo+(hi-lo)*(node+1)/2
        weights = (hi-lo)*weight/2*base.probe.bump_jet(b, 2., .3)[..., 0]
        for position, w in zip(b, weights):
            result += w*single_source_average(r, position, angular_order)
    return result


def case(r):
    coefficients = moments(*CONFIGURATIONS[-1])
    reference = exact_initial(r)
    shells = [dict(last=n, values=base.packed_jet(r, coefficients[:n+1]).tolist(),
                   relative_error=base.relative(base.packed_jet(r, coefficients[:n+1]), reference)) for n in CUTOFFS]
    full = np.array(shells[-1]['values'])
    actual = base.metric(r, coefficients, 1537)
    refined = base.metric(r, coefficients, 1793)
    time_control = base.packed_jet(r, moments(*CONFIGURATIONS[0]))
    source_control = base.packed_jet(r, moments(*CONFIGURATIONS[1]))
    moment2 = base.direct_moment(2)
    interior = r < 1/np.tan(base.boundary_map(1.3, 1.7)[0])
    expected = (1+r*r)*np.array([27*np.pi/(16*np.sqrt(2))*moment2.real, 0.,
                                 27*np.pi/(8*np.sqrt(2))*moment2.imag, 0.]) if interior else None
    return dict(r=r, shells=shells, reference=reference.tolist(), metric=actual.tolist(),
        prearrival=bool(interior), interior_lapse_target=None if expected is None else expected.tolist(),
        relative_error=base.relative(full, reference), absolute_error=float(np.max(abs(full-reference))),
        refinements=dict(shells=base.relative(shells[-2]['values'], full),
            time=base.relative(time_control, full), source=base.relative(source_control, full),
            absolute=dict(shells=float(np.max(abs(np.array(shells[-2]['values'])-full))),
                time=float(np.max(abs(time_control-full))), source=float(np.max(abs(source_control-full)))),
            angular=base.relative(exact_initial(r, 48, 128), reference),
            exact_source=base.relative(exact_initial(r, 64, 96), reference), lapse=base.relative(refined, actual)),
        interior_lapse_relative_error=None if expected is None else base.relative(actual, expected),
        negative_controls=dict(reversed_commutator=base.relative(-full, reference), zero_initial_metric=base.relative(np.zeros(4), actual)))


def make_report(workers=4):
    if not 1 <= workers <= 28:
        raise ValueError('Require1 to28 workers')
    failed = json.loads(base.OUT.read_text())
    if failed['all_gates_pass']:
        raise ValueError('Expected retained v1 failure')
    for path, digest in failed['provenance'].items():
        if base.prepared.join.sha(ROOT/path) != digest:
            raise ValueError('Frozen input changed: '+path)
    for config in CONFIGURATIONS:
        moments(*config)
    with ProcessPoolExecutor(max_workers=min(workers, len(base.RADII))) as pool:
        rows = list(pool.map(case, base.RADII))
    coeff = moments(*CONFIGURATIONS[-1])
    controls = [dict(energy=3+2*k, relative_error=base.relative(coeff[k], base.direct_moment(3+2*k)))
                for k in (0, 7, 32, 128)]
    nonzero, zeros = [r for r in rows if not r['prearrival']], [r for r in rows if r['prearrival']]
    gates = dict(pair_shell_identity=all(base.shell_control(k)['relative_error'] < 1e-10 for k in (0, 1, 3, 8)),
        source_coordinate_moments=all(r['relative_error'] < 1e-5 for r in controls),
        advanced_response=all(r['relative_error'] < 1e-5 for r in nonzero)
            and all(r['absolute_error'] < 1e-8 for r in zeros),
        modal_refinements=all(max(r['refinements'][k] for k in ('shells', 'time', 'source')) < 1e-5 for r in nonzero),
        prearrival_refinements=all(max(r['refinements']['absolute'].values()) < 1e-8 for r in zeros),
        exact_refinements=all(max(r['refinements'][k] for k in ('angular', 'exact_source')) < 1e-5 for r in nonzero),
        lapse_quadrature=all(r['refinements']['lapse'] < 1e-5 for r in rows),
        commutator_sign=all(r['negative_controls']['reversed_commutator'] > 1.9 for r in nonzero),
        interior_lapse=all(r['interior_lapse_relative_error'] < 1e-5 for r in zeros))
    paths = [str(base.OUT.relative_to(ROOT)), 'scripts/holographic_bulk_initial_commutator_refined.py',
        'tests/test_holographic_bulk_initial_commutator_refined.py',
        'docs/holographic_bulk_initial_commutator_refinement_20261004.md']
    return dict(schema='holographic-bulk-initial-commutator-v2', rows=rows, moments=controls,
        gates=gates, all_gates_pass=all(gates.values()), provenance={**failed['provenance'], **{p: base.prepared.join.sha(ROOT/p) for p in paths}},
        retained_failure=dict(path=str(base.OUT.relative_to(ROOT)), gates=failed['gates']),
        scope=failed['scope'], conventions=failed['conventions'],
        numerical=dict(cutoffs=list(CUTOFFS), angular_panels=[48, 64], source_panels=[96, 128],
                       configurations=list(map(list, CONFIGURATIONS)),
                       fourier_density='extended precision, then coefficients rounded to complex128', lapse_orders=[1537, 1793]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--report', type=Path, default=OUT)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    base.verify(report, json.loads(serialized))
    if args.verify:
        base.verify(json.loads(args.report.read_text()), report)
        print('Refined initial commutator replay passed')
    else:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        with args.report.open('x') as handle:
            handle.write(serialized)
        print(args.report)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Refined initial commutator failed; report retained')


if __name__ == '__main__':
    main()
