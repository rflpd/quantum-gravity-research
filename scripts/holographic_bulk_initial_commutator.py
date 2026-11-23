#!/usr/bin/env python3
"""Actual compact probe: global initial constrained commutator, not entropy."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_jacobi

import holographic_bulk_compact_pair as probe
import holographic_bulk_constraints as prepared
import holographic_bulk_fock_constraints as fock
from holographic_report_replay import verify

ROOT = prepared.ROOT
OUT = ROOT/'data/derived/holographic-bulk-initial-commutator-v1/report.json'
CUTOFFS = (128, 256, 512, 1024)
RADII = (.2, .8, 2., 5.)
CONFIGURATIONS = ((32768, 512), (65536, 256), (65536, 512))
KAPPA = 3/np.sqrt(2)


def boundary_map(s, b):
    s, b = np.broadcast_arrays(s, b)
    time = np.arctan(s+b)+np.arctan(s-b)
    angle = np.arctan(s+b)-np.arctan(s-b)
    omega = np.sqrt((1+(s+b)**2)*(1+(s-b)**2))/2
    return time, angle, omega


def source_density(time, source_order):
    time = np.asarray(time, dtype=float)
    if np.any(~np.isfinite(time)):
        raise ValueError('Require finite global times')
    lo = boundary_map(.7, 2.3)[0]
    hi = boundary_map(1.3, 1.7)[0]
    result = np.zeros_like(time)
    mask = (time > lo) & (time < hi)
    if not np.any(mask):
        return result
    b, weights = probe.source_rule(source_order)
    cot = 1/np.tan(time[mask, None])
    s = (1+b*b)/(np.sqrt(cot*cot+1+b*b)+cot)
    d = (1+(s+b)**2)*(1+(s-b)**2)
    # Omega^-3 ds/dT, with the original plane b measure retained.
    jacobian = 4/(np.sqrt(d)*(1+s*s+b*b))
    result[mask] = np.sum(weights*jacobian*probe.bump_jet(s, 1., .3)[..., 0], axis=-1)
    return result


@lru_cache(maxsize=6)
def moments(time_order, source_order, last=1024):
    if (not isinstance(time_order, int) or time_order < 2*(3+2*last)
            or last < 0):
        raise ValueError('Require a resolved positive-frequency grid and nonnegative cutoff')
    times = 2*np.pi*np.arange(time_order)/time_order
    density = np.zeros(time_order)
    for start in range(0, time_order, 128):
        density[start:start+128] = source_density(times[start:start+128], source_order)
    return 2*np.pi*np.fft.ifft(density)[3+2*np.arange(last+1)]


def direct_moment(energy, order=256):
    x, weights = np.polynomial.legendre.leggauss(order)
    s = 1+.3*x
    sw = .3*weights*probe.bump_jet(s, 1., .3)[..., 0]
    b, bw = probe.source_rule(order)
    time, _, omega = boundary_map(s[:, None], b[None, :])
    return np.sum(sw[:, None]*bw*omega**(-3)*np.exp(1j*energy*time))


def radial_basis(r, last):
    r = np.asarray(r, dtype=float)
    if np.any(~np.isfinite(r)) or np.any(r <= 0) or last < 0:
        raise ValueError('Require positive finite radii and nonnegative shell cutoff')
    a, x = 1+r*r, (1-r*r)/(1+r*r)
    dx, ddx = -4*r/a**2, -4/a**2+16*r*r/a**3
    p0, p1 = np.ones_like(r), 2*x-1
    d0, d1 = np.zeros_like(r), np.full_like(r, 2.)
    e0, e1 = np.zeros_like(r), np.zeros_like(r)
    result = [np.zeros(r.shape+(last+1,)) for _ in range(3)]
    for n in range(last+1):
        if n == 0:
            p, d, e = p0, d0, e0
        elif n == 1:
            p, d, e = p1, d1, e1
        else:
            aa = (2*n+1)*(n*(n+1)*x-1)/(n*n*(n+2))
            da = (2*n+1)*(n+1)/(n*(n+2))
            bb = (n-1)*(n+1)**2/(n*n*(n+2))
            p, d, e = aa*p1-bb*p0, aa*d1+da*p1-bb*d0, aa*e1+2*da*d1-bb*e0
            p0, p1, d0, d1, e0, e1 = p1, p, d1, d, e1, e
        pref = (-1.)**n*(n+1)*(n+2)/2*a**(-1.5)
        result[0][..., n] = pref*p
        result[1][..., n] = pref*(-3*r/a*p+d*dx)
        result[2][..., n] = pref*((-3/a+15*r*r/a**2)*p-6*r/a*d*dx+e*dx*dx+d*ddx)
    return result


def scalar_jet(r, coeff, t=0.):
    basis = radial_basis(r, len(coeff)-1)
    energy = 3+2*np.arange(len(coeff))
    phase = coeff*np.exp(-1j*energy*t)
    return {(a, b): -2*np.imag(np.sum(basis[b]*phase*(-1j*energy)**a, axis=-1))
            for a in range(4) for b in range(min(2, 3-a)+1)}


def lapse_modes(r, last, order):
    x, weights = roots_jacobi(order, 0, 1.5)
    w = 1/(1+r*r)
    z = w*(x+1)/2
    rr = np.sqrt(1/z-1)
    radial = radial_basis(rr, last)[0]
    return .5*(w/2)**2.5*np.sum(weights[:, None]*radial/z[:, None]**1.5, axis=0)


def metric(r, coeff, order=513):
    j = scalar_jet(r, coeff)
    energy = 3+2*np.arange(len(coeff))
    integral = lapse_modes(r, len(coeff)-1, order)
    itt = -2*np.imag(np.dot(integral, -energy**2*coeff))
    ittt = -2*np.imag(np.dot(integral, 1j*energy**3*coeff))
    a = 1+r*r
    return np.array([KAPPA*(j[0, 0]+a*itt), KAPPA*(r*j[0, 1]/a-r*r*j[0, 0]/a**2),
        KAPPA*(j[1, 0]+a*ittt), KAPPA*(r*j[1, 1]/a-r*r*j[1, 0]/a**2)])


def exact_initial(r, angular_order=512, source_order=512):
    angle = 2*np.pi*(np.arange(angular_order)+.5)/angular_order
    root, c, s = np.sqrt(1+r*r), np.cos(angle), np.sin(angle)
    d = root+r*c
    point = (np.zeros_like(d), 1/d, r*s/d)
    value, gradient, tensor = probe.plane_jet(point, source_order)
    jac = np.zeros((angular_order, 3, 3))  # plane t,z,x versus global phi,t,r
    jac[:, 0, 1] = root/d
    jac[:, 1, 0] = r*s/d**2
    jac[:, 1, 2] = -(r/root+c)/d**2
    jac[:, 2, 0] = r*c/d+r*r*s*s/d**2
    jac[:, 2, 2] = s/(root*d**2)
    global_tensor = np.einsum('nai,nab,nbj->nij', jac, tensor, jac)
    dt = np.einsum('na,na->n', jac[:, :, 1], gradient)
    return np.concatenate(([np.mean(value), np.mean(dt)], np.mean(global_tensor, axis=0).ravel()))


def packed_jet(r, coeff):
    j = scalar_jet(r, coeff)
    return np.concatenate(([j[0, 0], j[1, 0]], prepared.source_hessian(r, j).ravel()))


def relative(actual, expected):
    return float(np.linalg.norm(np.asarray(actual)-expected)/max(1e-10, np.linalg.norm(expected)))


def shell_control(k, r=.8, t=.17):
    p, q, c = fock.mode_grid(k)
    u, ur = fock.radial_modes(p, q, r)
    v, vr = u[::-1, ::-1], ur[::-1, ::-1]
    omega, other = 1.5+p+q, 1.5+2*k-p-q
    ell, a = p-q, 1+r*r
    product, radial = u*v, ur*vr
    contraction = omega*other*product/a+a*radial+ell**2*product/r**2-.75*product
    weight = c*c[::-1, ::-1]*np.exp(-1j*(3+2*k)*t)
    stress = np.zeros((3, 3), complex)
    for (i, j), value in {
        (0, 0): ell**2*product-r*r*contraction/2,
        (1, 1): -omega*other*product+a*contraction/2,
        (2, 2): radial-contraction/(2*a),
        (1, 2): -.5j*(omega*u*vr+other*ur*v),
        (0, 1): ell*(other-omega)*product/2,
        (0, 2): .5j*ell*(u*vr-ur*v),
    }.items():
        stress[i, j] = np.sum(weight*value)
        stress[j, i] = stress[i, j]
    basis = radial_basis(r, k)
    phase, energy = np.exp(-1j*(3+2*k)*t), 3+2*k
    jet = {(a, b): basis[b][k]*phase*(-1j*energy)**a for a in range(3) for b in range(3-a)}
    h = np.zeros((3, 3), complex)
    h[0, 0] = r*a*jet[0, 1]-r*r*jet[0, 0]
    h[1, 1] = jet[2, 0]-r*a*jet[0, 1]+a*jet[0, 0]
    h[2, 2] = jet[0, 2]+r/a*jet[0, 1]-jet[0, 0]/a
    h[1, 2] = h[2, 1] = jet[1, 1]-r/a*jet[1, 0]
    expected = 3*h/(32*np.pi)
    return dict(k=k, relative_error=relative(stress, expected))


def case(r):
    coeff = moments(*CONFIGURATIONS[-1])
    reference = exact_initial(r)
    shells = [dict(last=n, values=packed_jet(r, coeff[:n+1]).tolist(),
                   relative_error=relative(packed_jet(r, coeff[:n+1]), reference)) for n in CUTOFFS]
    full = np.array(shells[-1]['values'])
    angular = exact_initial(r, 256, 512)
    source = exact_initial(r, 512, 256)
    even_metric = metric(r, coeff)
    metric_low = metric(r, coeff, 769)
    return dict(r=r, shells=shells, reference=reference.tolist(), metric=even_metric.tolist(),
        relative_error=relative(full, reference), absolute_error=float(np.max(abs(full-reference))),
        refinements=dict(shells=relative(shells[-2]['values'], full),
            time=relative(packed_jet(r, moments(*CONFIGURATIONS[0])), full),
            source=relative(packed_jet(r, moments(*CONFIGURATIONS[1])), full),
            angular=relative(angular, reference), exact_source=relative(source, reference),
            lapse=relative(metric_low, even_metric)),
        negative_controls=dict(reversed_commutator=relative(-full, reference),
            zero_initial_metric=relative(np.zeros(4), even_metric)))


def make_report(workers=4):
    if not 1 <= workers <= 28:
        raise ValueError('Require1 to28 workers')
    for config in CONFIGURATIONS:
        moments(*config)
    with ProcessPoolExecutor(max_workers=min(workers, len(RADII))) as pool:
        rows = list(pool.map(case, RADII))
    coefficients = moments(*CONFIGURATIONS[-1])
    controls = []
    for k in (0, 7, 32, 128):
        direct = direct_moment(3+2*k)
        controls.append(dict(energy=3+2*k, fourier=[coefficients[k].real, coefficients[k].imag],
            direct=[direct.real, direct.imag], relative_error=relative(coefficients[k], direct)))
    shells = [shell_control(k) for k in (0, 1, 3, 8)]
    nonzero = [r for r in rows if np.linalg.norm(r['reference']) > 1e-8]
    zeros = [r for r in rows if np.linalg.norm(r['reference']) <= 1e-8]
    gates = dict(pair_shell_identity=all(r['relative_error'] < 1e-10 for r in shells),
        source_coordinate_moments=all(r['relative_error'] < 1e-5 for r in controls),
        advanced_response=all(r['relative_error'] < 1e-5 for r in nonzero)
            and all(r['absolute_error'] < 1e-8 for r in zeros),
        modal_refinements=all(max(r['refinements'][k] for k in ('shells', 'time', 'source')) < 1e-5 for r in nonzero),
        exact_refinements=all(max(r['refinements'][k] for k in ('angular', 'exact_source')) < 1e-5 for r in nonzero),
        lapse_quadrature=all(r['refinements']['lapse'] < 1e-5 for r in rows),
        commutator_sign=all(r['negative_controls']['reversed_commutator'] > 1.9 for r in nonzero))
    paths = ['scripts/holographic_bulk_initial_commutator.py', 'tests/test_holographic_bulk_initial_commutator.py',
        'docs/holographic_bulk_initial_commutator_protocol_20261004.md',
        'scripts/holographic_bulk_compact_pair.py', 'scripts/holographic_bulk_constraints.py',
        'scripts/holographic_bulk_fock_constraints.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-fock-constraints-v1/report.json',
        'data/derived/holographic-bulk-constraints-v1/report.json']
    return dict(schema='holographic-bulk-initial-commutator-v1', rows=rows, moments=controls, shell_controls=shells,
        gates=gates, all_gates_pass=all(gates.values()), provenance={p: prepared.join.sha(ROOT/p) for p in paths},
        conventions=dict(causal='i<[field,Q]>=-2Im W', metric='C[i<[T,Q]>], physical response divided by G',
            metric_entries=['tt', 'rr', 'dt_tt', 'dt_rr'], tensor_order=['phi', 't', 'r'], configurations=list(map(list, CONFIGURATIONS))),
        scope='Actual compact probe in global angular/parity-even initial constraint sector; not complete covariant cut, wedge restriction or entropy')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--report', type=Path, default=OUT)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(args.report.read_text()), report)
        print('Initial commutator replay passed')
    else:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        with args.report.open('x') as handle:
            handle.write(serialized)
        print(args.report)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Initial commutator check failed; report retained')


if __name__ == '__main__':
    main()
