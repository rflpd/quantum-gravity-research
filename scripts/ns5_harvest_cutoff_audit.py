#!/usr/bin/env python3
"""Challenge a pre-result leading prediction of sharp-cutoff causal leakage."""

import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
import sympy as sp

import ns5_spacelike_harvest as harvest


OUT = harvest.OUT.with_name('cutoff_audit.json')
PROTOCOL = harvest.ROOT/'docs/ns5_harvest_cutoff_hypothesis_20260930.md'


def spatial_integral(order):
    x, wx = harvest.parent.quadrature(order, harvest.CENTERS[0])
    y, wy = harvest.parent.quadrature(order, harvest.CENTERS[1])
    ZA, ZB = wx@harvest.expit(2*x), wy@harvest.expit(2*y)
    D = np.sum((wx/(1+np.exp(2*x)))[:, None]*(wy/(1+np.exp(2*y)))[None, :]/(x[:, None]-y[None, :])**2)
    t, wt = harvest.parent.quadrature(192, 0.)
    slopes = []
    for G in sorted({sum(pair) for pair in harvest.GAPS}):
        F = float(wt@(harvest.bump_density(t)*np.cos(G*t)))
        slopes.append(dict(G=G, F0=F, slope=float(F*D/(4*np.pi**2*ZA*ZB))))
    return dict(order=order, D=float(D), ZA=float(ZA), ZB=float(ZB), slopes=slopes)


def fourier_moment(outer_order, spatial_order):
    edges = np.arange(0., 3201., 16.)
    z, w = leggauss(outer_order)
    delta = ((edges[1:]+edges[:-1])[:, None]/2+8*z).ravel()
    weights = np.tile(8*w, len(edges)-1)
    values = []
    for center in harvest.CENTERS:
        x, wx = harvest.parent.quadrature(spatial_order, center)
        bx = wx/(1+np.exp(2*x))
        values.append(np.concatenate([np.exp(1j*block[:, None]*x)@bx for block in np.array_split(delta, 16)]))
    cross = (values[0]*values[1].conjugate()).real
    return dict(outer_order=outer_order, spatial_order=spatial_order,
                zeroth=float(2*weights@cross), absolute_first=float(2*weights@(delta*cross)),
                second=float(2*weights@(delta**2*cross)))


def symbolic():
    L, r, omega = sp.symbols('L r Omega', positive=True)
    expression = 2*L**2-2*L*r-r**2*sp.log((2*L-r)/r)
    integral = ((omega**2/2-r**2*sp.log(omega)).subs(omega, 2*L-r)
                -(omega**2/2-r**2*sp.log(omega)).subs(omega, r))
    residual = sp.simplify(sp.expand_log(integral-expression, force=True))
    E, Ep, d, Z = sp.symbols('E Ep delta Z', positive=True)
    factor = (2*2*E*Ep/(16*sp.pi**2*Z))*sp.Rational(1, 2)
    factor_residual = sp.simplify(factor.subs({E: (omega+d)/2, Ep: (omega-d)/2})
                                   -(omega**2-d**2)/(32*sp.pi**2*Z))
    return dict(omega_integral=str(residual), pair_factor=str(factor_residual),
                all_zero=residual == 0 and factor_residual == 0)


def calculate():
    harvest.sources()
    parent = json.loads(harvest.OUT.read_text())
    for key, path in (('script_sha256', Path(harvest.__file__)), ('protocol_sha256', harvest.PROTOCOL),
                      ('numerics_sha256', harvest.NUMERICS)):
        if parent[key] != harvest.sha(path):
            raise ValueError('Main calculation provenance changed')
    spatial = [spatial_integral(order) for order in (64, 96)]
    moments = [fourier_moment(*orders) for orders in ((16, 384), (24, 512))]
    expected_moment = -2*spatial[-1]['D']
    moment_errors = [abs(r['absolute_first']/expected_moment-1) for r in moments]
    results = {r['cutoff']: r['responses'] for r in parent['results']
               if r['orders'] == [36, 18] and r['B'] == 16 and r['spatial_order'] == 96 and r['time_order'] == 192}
    comparison = []
    for a, b in zip(harvest.CUTOFFS[:-1], harvest.CUTOFFS[1:]):
        for first, second in zip(results[a], results[b]):
            G = sum(first['gaps'])
            predicted = next(r['slope'] for r in spatial[-1]['slopes'] if r['G'] == G)
            slope = np.exp(-1j*G*harvest.T0)*(harvest.unpack(second['M_T'])-harvest.unpack(first['M_T']))/(b-a)
            comparison.append(dict(first=a, second=b, gaps=first['gaps'], prediction=predicted,
                                   observed_real=float(slope.real), observed_imag=float(slope.imag),
                                   relative_error=float(abs(slope.imag/predicted-1))))
    algebra = symbolic()
    checks = dict(algebra=algebra['all_zero'], spatial=abs(spatial[0]['D']/spatial[-1]['D']-1) < 1e-10,
                  fourier_moment=max(moment_errors) < 1e-7,
                  predicted_slope=max(r['relative_error'] for r in comparison if r['second'] == 320.) < .02)
    return dict(status='LEADING_SHARP_SQUARE_REGULATOR_TEST_NOT_NEW_PHYSICS',
                parent_sha256=harvest.sha(harvest.OUT), script_sha256=harvest.sha(Path(__file__)),
                protocol_sha256=harvest.sha(PROTOCOL), sympy_version=sp.__version__,
                spatial=spatial, fourier_moments=moments, fourier_relative_errors=moment_errors,
                symbolic=algebra, comparisons=comparison, checks={k: bool(v) for k, v in checks.items()},
                all_checks_pass=bool(all(checks.values())), full_exact_error_bound=None)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Cutoff audit replay differs')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Cutoff hypothesis failed; report retained')
