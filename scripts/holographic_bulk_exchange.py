#!/usr/bin/env python3
"""Radial-cutoff Euclidean descendant pairing; not a selected contour diagram."""

import argparse
from fractions import Fraction
from functools import lru_cache
import json
import math

import mpmath as mp
import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_moving_fourpoint import verify_report
import holographic_bulk_causal as differential
import holographic_bulk_metric as prepared

OUT = ROOT/'data/derived/holographic-bulk-exchange-v1/report.json'
RATIOS = ('.2', '.08', '.03', '.01')
SOURCE_ORDERS = ((12, 24), (20, 40), (32, 64))
RECEIPTS = {
    'data/raw/holographic-model-audit-v1/2512.11754v2.pdf':
        '169b4d656963817f26473702be368d96e807872d1c7a313aad1fd69f0d1d7d8a',
    'data/derived/holographic-model-audit-v1/2512.11754v2.txt':
        '31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7',
    'data/raw/holographic-bulk-inverse-v1/hep-th-9902042v1.pdf':
        'ae3063c8071875e56f6879587cc07f4990da731c0feffa654adcc0db879fc50b',
    'data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt':
        '4692cfce252e0cfe204851f2d507a6cc38ac22c1280d1fcc3ae43420412d65de',
}


def sources():
    for path, expected in RECEIPTS.items():
        if sha(ROOT/path) != expected:
            raise ValueError('Primary source receipt mismatch: '+path)
    return dict(receipts=dict(RECEIPTS), urls=['https://arxiv.org/pdf/2512.11754v2',
                                              'https://arxiv.org/pdf/hep-th/9902042v1'])


def positive(value):
    value = mp.mpf(value)
    if not mp.isfinite(value) or value <= 0:
        raise ValueError('Require finite positive cutoff and separation')
    return value


def parameter_integral(function, cutoff, separation):
    q = cutoff**2/separation**2
    top = 1/(1+2*q)

    def mapped(t):
        u = q*t/(1-t)
        return 2*function(u)*q/(1-t)**2

    splits = [mp.mpf(0)]+[mp.mpf(t) for t in ('.2', '.5', '.8', '.95') if mp.mpf(t) < top]+[top]
    return mp.quad(mapped, splits)


def boundary_pairing(cutoff, separation):
    cutoff, separation = positive(cutoff), positive(separation)
    q = cutoff*cutoff

    def integrand(u):
        v = u*(1-u)
        c, d = separation**2*v, q+separation**2*v
        return 24*mp.pi*q*q*v*v*(4*q**3-43*q*q*c+52*q*c*c-6*c**3)/d**8

    return parameter_integral(integrand, cutoff, separation)


def radial_power_integral(m, p, q, c):
    return sum(mp.binomial(m, k)*(-c)**(m-k)*(q+c)**(k-p+1)/(2*(p-k-1))
               for k in range(m+1))


def volume_pairing(cutoff, separation):
    cutoff, separation = positive(cutoff), positive(separation)
    q = cutoff*cutoff

    def integrand(u):
        v = u*(1-u)
        c = separation**2*v
        return mp.pi*(576*v*v*radial_power_integral(1, 5, q, c)
             -11520*separation**2*v**3*radial_power_integral(2, 7, q, c)
             +40320*separation**4*v**4*radial_power_integral(3, 9, q, c))

    return parameter_integral(integrand, cutoff, separation)


def original_boundary_array(cutoff, separation, order=64):
    r = np.asarray(separation, dtype=float)
    if not np.isfinite(cutoff) or cutoff <= 0 or np.any(~np.isfinite(r)) or np.any(r <= 0):
        raise ValueError('Require finite positive cutoff and separation')
    nodes, weights = np.polynomial.legendre.leggauss(order)
    d = (cutoff/r)**2
    top = 1/(1+2*d)
    t = top[..., None]*(nodes+1)/2
    u = d[..., None]*t/(1-t)
    w = t*(1-u)/(1-t)
    value = w*w*(4-43*w+52*w*w-6*w**3)/(1+w)**8/(1-t)**2
    normalized = 6*top*np.sum(weights*value, axis=-1)
    return 4*np.pi*normalized/r**6


def boundary_array(cutoff, separation):
    r = np.asarray(separation, dtype=float)
    if not np.isfinite(cutoff) or cutoff <= 0 or np.any(~np.isfinite(r)) or np.any(r <= 0):
        raise ValueError('Require finite positive cutoff and separation')
    delta = 4*(cutoff/r)**2
    a = 1+delta
    rational = np.polyval([-81, -516, 10924, -86528, 38784, 1792, 256], delta)
    coefficient = delta**2*np.polyval([81, 570, 2520, -30960, 88320, -13824], delta)
    root = np.sqrt(a)
    logarithm = np.log((root+1)**2/delta)/(2*root)
    normalized = (rational+coefficient*logarithm)/(256*a**7)
    return 4*np.pi*normalized/r**6


@lru_cache(maxsize=1)
def recurrence_identity():
    a, w, logterm = sp.symbols('a w logterm')
    q, v = (a-1)/4, (w-a+1)/4
    integrand = sp.expand(6*q*q*v*v*(4*q**3-43*q*q*v+52*q*v*v-6*v**3)/(w/4)**8)
    terms = {1: logterm}
    for n in range(2, 9):
        terms[n] = 1/(2*a*(n-1)*(a-1)**(n-1))+(2*n-3)*terms[n-1]/(2*a*(n-1))
    integrated = sum(integrand.coeff(w, -n)*terms[n] for n in range(1, 9))
    delta = a-1
    p = sum(sp.Integer(c)*delta**i for i, c in enumerate([256, 1792, 38784, -86528, 10924, -516, -81]))
    q = delta**2*sum(sp.Integer(c)*delta**i for i, c in enumerate([-13824, 88320, -30960, 2520, 570, 81]))
    return sp.cancel(integrated-(p+q*logterm)/(256*a**7)) == 0


def exact_moments():
    def beta(a, b):
        return Fraction(math.factorial(a-1)*math.factorial(b-1), math.factorial(a+b-1))

    endpoint = 4*beta(3, 5)-43*beta(4, 4)+52*beta(5, 3)-6*beta(6, 2)
    signed = beta(3, 2)-4*beta(2, 3)+beta(1, 4)
    with mp.workdps(50):
        a, b = 2-mp.sqrt(3), 2+mp.sqrt(3)
        profile = lambda v: (v*v-4*v+1)/(1+v)**5
        absolute = mp.pi*(mp.quad(profile, [0, a])-mp.quad(profile, [a, b])
                          +mp.quad(profile, [b, mp.inf]))
    return dict(endpoint=str(endpoint), signed_profile_over_pi=str(signed),
                absolute_profile=float(absolute), absolute_log_divergence=True)


def differentiated_controls():
    rows = []
    with mp.workdps(50):
        for values in (('.4', '.2', '-.3', '.7'), ('.8', '-.4', '.5', '1.4')):
            z, x, y, r = map(mp.mpf, values)
            coords = [z, x, y]

            def field(center):
                return lambda z, x, y: z**3/(z*z+(x-center)**2+y*y)**3

            def hessian(f):
                df = [differential.derivative(f, coords, i) for i in range(3)]
                gamma = lambda c, a, b: (-int(c == b)*int(a == 0)-int(c == a)*int(b == 0)
                                        +int(a == b)*int(c == 0))/z
                return mp.matrix([[differential.derivative(f, coords, a, b)
                    -sum(gamma(c, a, b)*df[c] for c in range(3))
                    -int(a == b)*f(*coords)/z**2 for b in range(3)] for a in range(3)])

            f1, f2 = field(0), field(r)
            h1, h2 = hessian(f1), hessian(f2)
            bulk = z*sum(h1[a, b]*h2[a, b] for a in range(3) for b in range(3))
            s1, s2 = z*z+x*x+y*y, z*z+(x-r)**2+y*y
            target = 96*z**3/(s1**3*s2**3)-576*z**5*r*r/(s1**4*s2**4)+576*z**7*r**4/(s1**5*s2**5)
            boundary = -z*sum(h1[0, a]*differential.derivative(f2, coords, a) for a in range(3))
            hzz = 8*z/s1**3-48*z**3/s1**4+48*z**5/s1**5
            radial_product = hzz*(3*z*z/s2**3-6*z**4/s2**4)
            mixed_product = (144*z**5/s1**4-288*z**7/s1**5)*(x*(x-r)+y*y)/s2**4
            expected_boundary = -z*(radial_product+mixed_product)
            rows.append(dict(parameters=list(values), bulk_relative_error=float(abs(bulk/target-1)),
                             boundary_relative_error=float(abs(boundary/expected_boundary-1))))
    return rows


def point_controls():
    rows = []
    with mp.workdps(60):
        for r in map(mp.mpf, ('.7', '1', '1.4')):
            expected = 4*mp.pi/r**6
            checks = []
            for ratio in map(mp.mpf, RATIOS):
                e = r*ratio
                boundary, volume = boundary_pairing(e, r), volume_pairing(e, r)
                fast = boundary_array(float(e), float(r))
                original = original_boundary_array(float(e), float(r))
                checks.append(dict(cutoff=float(e), ratio=float(ratio), boundary=float(boundary),
                                   volume=float(volume), route_relative_error=float(abs(boundary/volume-1)),
                                   limit_relative_error=float(abs(boundary/expected-1)),
                                   fast_relative_error=float(abs(mp.mpf(float(fast))/boundary-1)),
                                   original_gauss_relative_error=float(abs(mp.mpf(float(original))/boundary-1))))
            rows.append(dict(separation=float(r), limit=float(expected), checks=checks))
    return rows


def source_pairing(ns, nphi):
    b, eta, weights = prepared.source_grid(ns, nphi)
    norm = 0.
    values = {e: 0. for e in (.1, .05, .02)}
    for start in range(0, len(b), 16):
        end = start+16
        r = np.sqrt((b[start:end, None]-b[None, :])**2+(eta[start:end, None]+eta[None, :])**2)
        weight = weights[start:end, None]*weights[None, :]
        norm += float(np.sum(weight/r**6))
        for e in values:
            values[e] += float(np.sum(weight*boundary_array(e, r)))
    expected = 4*np.pi*norm
    return dict(source_orders=[ns, nphi], boundary_norm=norm, limiting_bilinear=expected,
                support_gap=float(2*np.min(abs(eta))),
                cutoffs=[dict(cutoff=e, bilinear=values[e], relative_error=abs(values[e]/expected-1)) for e in values])


def direct_coordinates(cutoff, order, bulk):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    nodes, weights = (nodes+1)/2, weights/2
    u, v = nodes[:, None, None], nodes[None, :, None]
    z = cutoff/(1-nodes[None, None, :]) if bulk else cutoff
    quadrature = weights[:, None, None]*weights[None, :, None]
    if bulk:
        quadrature = quadrature*weights[None, None, :]*cutoff/(1-nodes[None, None, :])**2
    y, jy = z*v/(1-v), z/(1-v)**2
    top = 1/(1+2*z)
    near, jnear = z*u*top/(1-u*top), z*top/(1-u*top)**2
    far, jfar = z*u/(1-u), z/(1-u)**2
    total = 0.
    for x, jx in ((-far, jfar), (near, jnear), (1-near, jnear), (1+far, jfar)):
        s1, s2 = z*z+x*x+y*y, z*z+(x-1)**2+y*y
        if bulk:
            contraction = 1-2*z*z/(s1*s2)
            density = 48*z**3/(s1**3*s2**3)*(3*contraction**2-1)
        else:
            hzz = 8*z/s1**3-48*z**3/s1**4+48*z**5/s1**5
            radial = hzz*(3*z*z/s2**3-6*z**4/s2**4)
            mixed = (144*z**5/s1**4-288*z**7/s1**5)*(x*(x-1)+y*y)/s2**4
            density = -z*(radial+mixed)
        total += float(np.sum(2*quadrature*jx*jy*density))
    return total


def direct_controls():
    rows = []
    for cutoff in (.2, .08):
        with mp.workdps(60):
            target = float(boundary_pairing(str(cutoff), '1'))
        checks = []
        for order in (32, 64, 96):
            bulk, boundary = direct_coordinates(cutoff, order, True), direct_coordinates(cutoff, order, False)
            checks.append(dict(order=order, bulk=bulk, boundary=boundary,
                               bulk_relative_error=abs(bulk/target-1),
                               boundary_relative_error=abs(boundary/target-1)))
        rows.append(dict(cutoff=cutoff, separation=1., target=target, checks=checks))
    return rows


def make_report():
    moments = exact_moments()
    local = differentiated_controls()
    points = point_controls()
    direct = direct_controls()
    smears = [source_pairing(*order) for order in SOURCE_ORDERS]
    original = json.loads((ROOT/'data/derived/holographic-bulk-source-v1/report.json').read_text())
    frozen_norm = float(original['compact']['norm_to_32'])
    gates = dict(
        exact_recurrence=recurrence_identity(),
        exact_endpoint=moments['endpoint'] == '1/12',
        signed_zero_moment=moments['signed_profile_over_pi'] == '0',
        absolute_divergence_retained=moments['absolute_profile'] > .01,
        differentiated_bulk=all(r['bulk_relative_error'] < 1e-35 for r in local),
        differentiated_boundary=all(r['boundary_relative_error'] < 1e-35 for r in local),
        reduced_cutoff_routes=all(c['route_relative_error'] < 1e-35 for r in points for c in r['checks']),
        direct_coordinate_bulk=all(r['checks'][-1]['bulk_relative_error'] < 1e-9 for r in direct),
        direct_coordinate_boundary=all(r['checks'][-1]['boundary_relative_error'] < 1e-9 for r in direct),
        point_limit=all(r['checks'][-1]['limit_relative_error'] < .02 for r in points),
        point_convergence=all(all(a['limit_relative_error'] > b['limit_relative_error']
            for a, b in zip(r['checks'], r['checks'][1:])) for r in points),
        vectorized_integral=all(c['fast_relative_error'] < 1e-8 for r in points for c in r['checks']),
        fixed_source_norm=abs(smears[-1]['boundary_norm']/frozen_norm-1) < 1e-5,
        source_refinement=all(abs(a['bilinear']/b['bilinear']-1) < 1e-5
                              for a, b in zip(smears[-1]['cutoffs'], smears[-2]['cutoffs'])),
        source_cutoff_convergence=all(a['relative_error'] > b['relative_error']
            for a, b in zip(smears[-1]['cutoffs'], smears[-1]['cutoffs'][1:])),
        source_limit=smears[-1]['cutoffs'][-1]['relative_error'] < .1,
        disjoint_sources=all(r['support_gap'] > .48 for r in smears))
    paths = ['docs/holographic_bulk_exchange_protocol_20261004.md',
             'docs/holographic_bulk_exchange_argument_20261004.md',
             'docs/holographic_bulk_exchange_review_20261004.md',
             'scripts/holographic_bulk_exchange.py', 'tests/test_holographic_bulk_exchange.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_causal.py',
             'data/derived/holographic-bulk-source-v1/report.json',
             'data/derived/holographic-bulk-inverse-v1/report.json',
             'data/derived/holographic-bulk-ward-v1/report.json']
    return dict(schema='holographic-bulk-exchange-v1', provenance={p: sha(ROOT/p) for p in paths},
                primary_sources=sources(),
                moments=moments, differentiated=local, points=points, direct_coordinates=direct, sources=smears,
                frozen_source_norm=frozen_norm, gates=gates, all_gates_pass=all(gates.values()),
                analytic_exchange=dict(
                    unit_composite_ordered_exchange_over_G=9*smears[-1]['limiting_bilinear']/(64*np.pi),
                    kernel_coefficient_Q_over_G='9/8', kernel_coefficient_unit_over_G='9/16',
                    domain='Fixed disjoint smooth Euclidean source supports; declared bulk-only composite scheme',
                    common_cutoff_basis='Independent complete-kernel absolute-convergence proof, not a six-dimensional numerical run'),
                scope=dict(cutoff_descendant_bilinear=True, disjoint_source_limit=True,
                           common_cutoff_double_inverse=True, fixed_cap_continuation=False,
                           selected_diagram=False, full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = make_report()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Euclidean pairing report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write('\n')
        print(OUT)
    print(json.dumps(result['gates'], indent=2))
    if not result['all_gates_pass']:
        raise SystemExit('Frozen Euclidean pairing gate failed; report retained')


if __name__ == '__main__':
    main()
