#!/usr/bin/env python3
"""Reconstruct the actual-source stress and constrained metric from scalar pairs."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from scipy.special import eval_jacobi, gammaln

import holographic_bulk_constraints as target
from holographic_report_replay import verify

ROOT = target.ROOT
OUT = ROOT/'data/derived/holographic-bulk-fock-constraints-v1/report.json'
DELTA, MASS2 = 1.5, -.75
CUTOFFS = (8, 16, 24, 32)


def cutoff_check(last):
    if isinstance(last, bool) or not isinstance(last, int) or not 0 <= last <= 64:
        raise ValueError('Require an integer shell cutoff between 0 and 64')


@lru_cache(maxsize=256)
def moment(energy, order=96):
    target.join.prepared.order_check(order)
    if not np.isfinite(energy) or energy <= 0:
        raise ValueError('Require finite positive pair energy')
    x, weights = np.polynomial.legendre.leggauss(order)
    s = x+1
    return float(np.dot(weights, np.exp(-s-1/s-1/(2-s)-energy*(s+.5))))


def radial_modes(p, q, r):
    p, q = np.broadcast_arrays(np.asarray(p), np.asarray(q))
    if (np.any(~np.isfinite(p)) or np.any(~np.isfinite(q))
            or np.any(p < 0) or np.any(q < 0) or np.any(p != np.floor(p))
            or np.any(q != np.floor(q))):
        raise ValueError('Require nonnegative integer mode indices')
    r = np.asarray(r, dtype=float)
    if np.any(~np.isfinite(r)) or np.any(r <= 0):
        raise ValueError('Require finite positive radius')
    n, ell = np.minimum(p, q).astype(int), np.abs(p-q).astype(int)
    a = 1+r*r
    x = (1-r*r)/a
    norm = (-1.)**n*np.exp((gammaln(n+1)+gammaln(n+ell+DELTA)
        -gammaln(n+ell+1)-gammaln(n+DELTA))/2)/np.sqrt(2*np.pi)
    pref = norm*(r/np.sqrt(a))**ell*a**(-DELTA/2)
    poly = eval_jacobi(n, ell, DELTA-1, x)
    dpoly = np.where(n == 0, 0., (n+ell+DELTA)/2
                     *eval_jacobi(np.maximum(n-1, 0), ell+1, DELTA, x))
    return pref*poly, pref*((ell/r-(ell+DELTA)*r/a)*poly-4*r/a**2*dpoly)


@lru_cache(maxsize=8)
def mode_grid(last):
    cutoff_check(last)
    p, q = np.meshgrid(np.arange(last+1), np.arange(last+1), indexing='ij')
    c = np.exp((gammaln(DELTA+p)+gammaln(DELTA+q)-2*gammaln(DELTA)
                -gammaln(p+1)-gammaln(q+1))/2)
    return p, q, c


def pair_response(t, r, last=32, source_order=96, radial_only=False):
    cutoff_check(last)
    if not np.isfinite(t) or abs(t) > .3:
        raise ValueError('Restrict this check to the tested source-free time collar')
    radii = np.asarray(r, dtype=float)
    p, q, c = mode_grid(last)
    rr = radii[..., None, None]
    modes, deriv = radial_modes(p, q, rr)
    a = 1+rr*rr
    stress = np.zeros(radii.shape+(3, 3))  # phi,t,r, lower indices
    phi2 = np.zeros_like(radii)
    for k in range(last+1):
        sl = (slice(None, k+1), slice(None, k+1))
        u, ur = modes[..., :k+1, :k+1], deriv[..., :k+1, :k+1]
        v, vr = u[..., ::-1, ::-1], ur[..., ::-1, ::-1]
        pp, qq = p[sl], q[sl]
        omega, other = DELTA+pp+qq, DELTA+2*k-pp-qq
        ell, energy = pp-qq, 3+2*k
        pair = -np.sqrt(2)*c[sl]*c[sl][::-1, ::-1]*moment(energy, source_order)
        if radial_only:
            pair = pair*(ell == 0)
        real_weight = 2*pair*np.cos(energy*t)
        imag_weight = 2*pair*np.sin(energy*t)
        product, radial = u*v, ur*vr
        contraction = omega*other*product/a+a*radial+ell**2*product/rr**2+MASS2*product
        values = {
            (0, 0): (ell**2*product-rr**2*contraction/2)*real_weight,
            (1, 1): (-omega*other*product+a*contraction/2)*real_weight,
            (2, 2): (radial-contraction/(2*a))*real_weight,
            (1, 2): -(omega*u*vr+other*ur*v)/2*imag_weight,
            (0, 1): ell*(other-omega)*product/2*real_weight,
            (0, 2): ell*(u*vr-ur*v)/2*imag_weight,
        }
        for (i, j), value in values.items():
            stress[..., i, j] += np.sum(value, axis=(-2, -1))
            if i != j:
                stress[..., j, i] = stress[..., i, j]
        phi2 += np.sum(real_weight*product, axis=(-2, -1))
    return stress, phi2


def metric_potentials(t, r, last=32, source_order=96, radial_order=96):
    if not np.isfinite(r) or r <= 0:
        raise ValueError('Require finite positive observation radius')
    x, weights = np.polynomial.legendre.leggauss(radial_order)
    s = r*(x+1)/2
    stress, _ = pair_response(t, s, last, source_order)
    mass = -16*np.pi*r/2*np.dot(weights, s*stress[:, 1, 1]/(1+s*s))
    y0 = r/(1+r)
    y = y0+(1-y0)*(x+1)/2
    s = y/(1-y)
    stress, _ = pair_response(t, s, last, source_order)
    lapse = -8*np.pi*(1-y0)/2*np.dot(weights, s/(1-y)**2
        *(stress[:, 2, 2]+stress[:, 1, 1]/(1+s*s)**2))
    return np.array([mass, lapse])


def one_particle_energy(n, ell, order=96):
    x, weights = np.polynomial.legendre.leggauss(order)
    y = (x+1)/2
    r = y/(1-y)
    u, ur = radial_modes(n+ell, n, r)
    a, omega = 1+r*r, DELTA+2*n+ell
    # Number-state Wick contraction has u* u, unlike vacuum-to-pair u u.
    tt = omega**2*u*u+a*a*ur*ur+a*(ell*ell/r**2+MASS2)*u*u
    return float(np.pi*np.dot(weights, r/a*tt/(1-y)**2))


def case(point):
    t, r = point
    j = target.source_jet(t, r)
    expected = target.KAPPA*target.source_hessian(r, j)/(16*np.pi)
    expected_phi = -j[0, 0]/(np.sqrt(2)*np.pi)
    rows = []
    for last in CUTOFFS:
        stress, phi = pair_response(t, r, last)
        rows.append(dict(last=last, stress=stress.tolist(), phi_square=float(phi),
            relative_error=dict(stress=target.relative(stress, expected), phi_square=target.relative(phi, expected_phi))))
    stress, phi = pair_response(t, r)
    coarse, _ = pair_response(t, r, source_order=64)
    partial, _ = pair_response(t, r, radial_only=True)
    potentials = metric_potentials(t, r)
    original = target.potentials(r, j, target.lapse_integrals(t, r))
    lower = metric_potentials(t, r, radial_order=64)
    source_lower = metric_potentials(t, r, source_order=64)
    return dict(t=t, r=r, shells=rows, target_stress=expected.tolist(), target_phi_square=float(expected_phi),
        potentials=potentials.tolist(), target_potentials=original.tolist(),
        relative_error=dict(stress=target.relative(stress, expected), phi_square=target.relative(phi, expected_phi),
            mass=target.relative(potentials[0], original[0]), lapse=target.relative(potentials[1], original[1])),
        refinements=dict(shells=target.relative(rows[-2]['stress'], stress), source=target.relative(coarse, stress),
            radial=target.relative(lower, potentials), metric_source=target.relative(source_lower, potentials)),
        negative_controls=dict(missing_bra=target.relative(stress/2, expected), radial_modes_only=target.relative(partial, expected)))


def make_report(workers=12):
    if not 1 <= workers <= 28:
        raise ValueError('Require between1 and28 independent workers')
    target.jet_functions()
    with ProcessPoolExecutor(max_workers=min(workers, len(target.POINTS))) as pool:
        rows = list(pool.map(case, target.POINTS))
    energies = []
    for n, ell in ((0, 0), (1, 0), (0, 1), (1, 2)):
        actual = one_particle_energy(n, ell)
        energies.append(dict(n=n, ell=ell, expected=DELTA+2*n+ell, energy=actual, asymptotic_mass=-8*actual,
            relative_error=target.relative(actual, DELTA+2*n+ell),
            refinements=dict(radial=target.relative(one_particle_energy(n, ell, 64), actual))))
    gates = dict(actual_pair_stress=all(r['relative_error']['stress'] < 1e-8 for r in rows),
        actual_phi_square=all(r['relative_error']['phi_square'] < 1e-8 for r in rows),
        shell_convergence=all(r['refinements']['shells'] < 1e-8 for r in rows),
        independent_metric=all(max(r['relative_error'][k] for k in ('mass', 'lapse')) < 1e-7 for r in rows),
        independent_quadratures=all(max(r['refinements'].values()) < 1e-7 for r in rows),
        positive_energy_control=all(r['relative_error'] < 1e-9 and r['refinements']['radial'] < 1e-9 for r in energies),
        negative_controls=all(r['negative_controls']['missing_bra'] > .49 for r in rows)
            and max(r['negative_controls']['radial_modes_only'] for r in rows) > .01)
    paths = ['scripts/holographic_bulk_fock_constraints.py', 'tests/test_holographic_bulk_fock_constraints.py',
        'docs/holographic_bulk_fock_constraint_protocol_20261004.md', 'scripts/holographic_bulk_constraints.py',
        'scripts/holographic_bulk_source.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-constraints-v1/report.json', 'data/derived/holographic-bulk-source-v1/report.json',
        'docs/holographic_bulk_source_argument_20261001.md', 'docs/holographic_bulk_source_compact_protocol_20261001.md',
        'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-fock-constraints-v1', rows=rows, one_particle=energies,
        gates=gates, all_gates_pass=all(gates.values()), provenance={p: target.join.sha(ROOT/p) for p in paths},
        scope='Leading canonical scalar vacuum-to-pair metric matrix element in angular sector zero; no full SK cut, order-G state renormalization or entropy',
        conventions=dict(delta=DELTA, mass_squared=MASS2, metric='h1/G', source='compact with gap .5',
            pair='ordered K=-sqrt(2)c_a c_b M(E)', source_order=96, radial_order=96, cutoffs=list(CUTOFFS)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=12)
    parser.add_argument('--report', type=Path, default=OUT)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(args.report.read_text()), report)
        print('Scalar-pair constraint replay passed')
    else:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        with args.report.open('x') as stream:
            stream.write(serialized)
        print(args.report)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scalar-pair constraint check failed; report retained')


if __name__ == '__main__':
    main()
