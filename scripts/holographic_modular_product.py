#!/usr/bin/env python3
"""Unbounded direct-sum challenge and continuum K4 certificate provenance."""

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np

import holographic_continuum_domain as domain
import holographic_modular_moment as moment
import holographic_modular_product_sources as source

ROOT = source.ROOT
OUT = source.DERIVED / 'report.json'
PROTOCOL = ROOT / 'docs/holographic_modular_product_protocol_20261001.md'
ARGUMENT = ROOT / 'docs/holographic_modular_product_argument_20261001.md'
PROBABILITY = np.array([.7, .3])
B = np.array([[1., .7+.2j], [.7-.2j, -.5]])


def geometric_moments(order):
    if type(order) is not int or order < 0:
        raise ValueError('Expected a nonnegative integer moment order')
    moments = [1]
    for k in range(1, order+1):
        moments.append(1 + sum(math.comb(k, r)*moments[r] for r in range(k)))
    return moments


def geometric_tail(order, cutoff):
    if type(cutoff) is not int or cutoff < 0:
        raise ValueError('Expected a nonnegative integer block cutoff')
    moments = geometric_moments(order)
    numerator = sum(math.comb(order, r)*cutoff**(order-r)*moments[r] for r in range(order+1))
    return Fraction(numerator, 2**cutoff)


def hs_square(matrix):
    return float(np.sum(abs(matrix)**2))


def sandwich(matrix, power):
    return PROBABILITY[:, None]**power * matrix * PROBABILITY[None, :]**power


def modular(matrix, power):
    return (PROBABILITY[:, None]/PROBABILITY[None, :])**power * matrix


def unbounded_control(cutoff):
    if not math.isfinite(cutoff) or cutoff <= 0:
        raise ValueError('Spectral cutoff must be finite and positive')
    eigenvalues, vectors = np.linalg.eigh(B)
    if min(abs(eigenvalues)) <= 1e-12:
        raise ValueError('This finite-support spectral clipping control requires invertible B')
    last = math.floor(cutoff/min(abs(eigenvalues)))
    base_u, base_w = sandwich(B, .25), sandwich(B, .125)
    base_k, base_square = B @ base_u, base_w @ base_w
    full_fourth = geometric_moments(4)[4]*hs_square(base_square)
    sixth = geometric_moments(6)[6]*float(np.dot(PROBABILITY, np.diag(np.linalg.matrix_power(B, 6)).real))
    sums = dict(u_error_squared=0., k_error_squared=0., product_error_squared=0.,
                modular_image_error_squared=0., w_error_fourth=0., w_cut_fourth=0.)
    max_identity = 0.
    for j in range(1, last+1):
        spectral = j*eigenvalues
        clipped = np.where(abs(spectral) <= cutoff, spectral, 0.)
        am = (vectors*clipped[None, :]) @ vectors.conj().T
        um, wm = sandwich(am, .25), sandwich(am, .125)
        km, square = am @ um, wm @ wm
        dw, dk, ds = wm-j*base_w, km-j*j*base_k, square-j*j*base_square
        weight = math.ldexp(1., -j)
        sums['u_error_squared'] += weight*hs_square(um-j*base_u)
        sums['k_error_squared'] += weight*hs_square(dk)
        sums['product_error_squared'] += weight*hs_square(ds)
        sums['modular_image_error_squared'] += weight*hs_square(modular(dk, .125))
        sums['w_error_fourth'] += weight*hs_square(dw @ dw)
        sums['w_cut_fourth'] += weight*hs_square(square)
        max_identity = max(max_identity, float(np.max(abs(modular(km, .125)-square))))
    # Every omitted block has a_m=0; its error is an exact geometric tail.
    tail2, tail4 = float(geometric_tail(2, last)), float(geometric_tail(4, last))
    sums['u_error_squared'] += tail2*hs_square(base_u)
    sums['k_error_squared'] += tail4*hs_square(base_k)
    sums['product_error_squared'] += tail4*hs_square(base_square)
    sums['modular_image_error_squared'] += tail4*hs_square(modular(base_k, .125))
    sums['w_error_fourth'] += tail4*hs_square(base_square)
    multiplication_error_bound = math.sqrt(sixth)/cutoff
    multiplication_error = cutoff*math.sqrt(sums['u_error_squared'])
    holder = (sums['w_cut_fourth']**.25+full_fourth**.25)*sums['w_error_fourth']**.25
    return dict(cutoff=cutoff, last_nonzero_block=last, full_L4_fourth=full_fourth,
                sixth_reference_moment=sixth, exact_tail_second=str(geometric_tail(2, last)),
                exact_tail_fourth=str(geometric_tail(4, last)), **sums,
                scaled_u_error=multiplication_error, sixth_moment_bound=multiplication_error_bound,
                sixth_bound_ratio=multiplication_error/multiplication_error_bound,
                product_error=math.sqrt(sums['product_error_squared']), holder_bound=holder,
                holder_ratio=math.sqrt(sums['product_error_squared'])/holder,
                maximum_bounded_identity_error=max_identity)


def tail_controls():
    rows = []
    with mp.workdps(65):
        for order in (2, 4, 6):
            for cutoff in (0, 24, 48):
                exact = geometric_tail(order, cutoff)
                expected = mp.mpf(exact.numerator)/exact.denominator
                direct = mp.fsum(mp.mpf(j)**order/mp.mpf(2)**j for j in range(cutoff+1, cutoff+501))
                rows.append(dict(order=order, cutoff=cutoff, exact=str(exact),
                                 relative_error=float(abs(direct/expected-1))))
    return rows


def polarization_control():
    c = np.array([[.2, -.3+.4j], [-.3-.4j, .8]])
    wb, wc = sandwich(B, .125), sandwich(c, .125)
    def fourth(r):
        w = wb+r*wc
        return hs_square(w @ w)
    values = [fourth(r) for r in range(5)]
    # Exact degree-four evaluation at -1 from values at 0,1,2,3,4.
    coefficients = [5, -10, 10, -5, 1]
    interpolated = sum(a*b for a, b in zip(coefficients, values))
    direct = fourth(-1)
    wrong = sum(abs(a)*b for a, b in zip(coefficients, values))
    return dict(nonnegative_values=values, extrapolation_coefficients=coefficients,
                direct_minus_one=direct, inferred_minus_one=interpolated,
                absolute_error=abs(interpolated-direct), wrong_sign_error=abs(wrong-direct))


def physical_certificates():
    frozen = json.loads(moment.OUT.read_text())
    rows = []
    for old in frozen['rows']:
        t, c, r = old['time'], old['center'], old['radius']
        p = moment.moving.parameters(t, c, r)
        amplitude = (np.sin(p['plus'])*np.sin(p['minus']))**.75
        k4 = amplitude**8*moment.wick_sum(lambda tau,e:moment.contraction(tau,e,p['plus'],p['minus']))
        rows.append(dict(time=t, center=c, radius=r, continuum_L4_fourth=float(k4),
                         error_bound_around_Q=float(.5*k4**.75),
                         uniform_R9_bound=old['uniform_envelope'],
                         previous_moment_relative_difference=float(abs(k4/old['K4']-1))))
    return rows


def calculate():
    sources = source.sources(selected=['araki-masuda1982'])
    controls = [unbounded_control(m) for m in (2., 4., 8., 16., 32.)]
    tails, polarization, physical = tail_controls(), polarization_control(), physical_certificates()
    checks = dict(
        exact_geometric_moments=geometric_moments(6) == [1, 2, 6, 26, 150, 1082, 9366],
        independent_geometric_tails=all(r['relative_error'] < 1e-55 for r in tails),
        sixth_moment_graph_control=all(r['sixth_bound_ratio'] <= 1+1e-10 for r in controls),
        holder_product_control=all(r['holder_ratio'] <= 1+1e-10 for r in controls),
        closed_product_algebra=all(abs(r['product_error_squared']-r['modular_image_error_squared'])
                                  <= 1e-10*(1+abs(r['product_error_squared'])) for r in controls),
        bounded_block_identity=all(r['maximum_bounded_identity_error'] < 1e-10 for r in controls),
        unbounded_graph_error_decreases=controls[-1]['k_error_squared'] < controls[0]['k_error_squared'],
        polarization_identity=polarization['absolute_error'] < 1e-10,
        wrong_sign_rejected=polarization['wrong_sign_error'] > 1.,
        physical_K4_unchanged=all(r['previous_moment_relative_difference'] < 2e-10 for r in physical),
        uniform_R9_envelope=all(r['error_bound_around_Q'] <= r['uniform_R9_bound'] for r in physical))
    paths = [Path(__file__), Path(source.__file__), PROTOCOL, ARGUMENT, Path(domain.__file__),
             Path(moment.__file__), ROOT/'scripts/holographic_cutoff_lp.py',
             ROOT/'docs/holographic_cutoff_lp_argument_20260930.md',
             ROOT/'docs/holographic_entropy_continuum_transfer_20260930.md',
             ROOT/'data/derived/holographic-cutoff-lp-v1/report.json',
             ROOT/'data/derived/holographic-continuum-domain-v1/report.json', moment.OUT,
             ROOT/'data/raw/holographic-modular-moment-v1/1609.08462v4.pdf',
             ROOT/'data/derived/holographic-modular-moment-v1/1609.08462v4.txt']
    return domain.canonical(dict(
        hashes={str(p.relative_to(ROOT)):source.sha(p) for p in paths}, sources=sources,
        source_failure=dict(id='terp1981', url=source.SOURCES['terp1981'],
                            result='HTTP 404 observed; source not archived or used'),
        checks=checks, all_checks_pass=all(checks.values()),
        unbounded_direct_sum_controls=controls, geometric_tail_controls=tails,
        polarization_control=polarization, physical_certificates=physical,
        scope=dict(proof_status='Working written derivation; not formally verified or externally reviewed',
                   continuum_L4_identity_established=True, entropy_bound_around_abstract_Q=True,
                   Q_equals_spectral_D2_proved=False, empirical_confirmation=False,
                   novelty_established=False, goal_complete=False)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen modular-product report exists')
    report = calculate()
    if args.verify:
        domain.compare(json.loads(OUT.read_text()), report)
        print('Modular-product numerical replay passed (not a bitwise assertion)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps(report['checks'], indent=2))
    if not report['all_checks_pass']:
        raise SystemExit(1)
