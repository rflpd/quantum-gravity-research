#!/usr/bin/env python3
"""Known leading scalar one-loop MI: contour, replica and bulk-kernel controls."""

import argparse
from functools import lru_cache
import json
from pathlib import Path
import platform

import mpmath as mp
import sympy as sp

import holographic_quantum_sources as source


ROOT = source.ROOT
PROTOCOL = ROOT / 'docs/holographic_quantum_static_protocol_20260930.md'
OUT = source.DERIVED / 'report.json'
DIMENSIONS = ('1.25', '1.5', '2', '2.5')
CUTOFFS = ('.02', '.01', '.005', '.0025')
N = sp.Symbol('n', positive=True)


def coefficient(delta):
    delta = mp.mpf(delta)
    if not mp.isfinite(delta) or delta <= 1:
        raise ValueError('This model uses standard quantization with Delta > 1')
    return (mp.sqrt(mp.pi) * mp.gamma(2 * delta + 1)
            / (mp.power(4, 2 * delta + 1) * mp.gamma(2 * delta + mp.mpf('1.5'))))


def green(distance, delta):
    distance, delta = mp.mpf(distance), mp.mpf(delta)
    if not mp.isfinite(distance) or distance <= 0 or not mp.isfinite(delta) or delta <= 1:
        raise ValueError('Require positive distance and standard Delta > 1')
    return mp.exp(-(delta - 1) * distance) / (4 * mp.pi * mp.sinh(distance))


def boundary_kernel(s, delta, cutoff):
    cutoff = mp.mpf(cutoff)
    if not mp.isfinite(cutoff) or cutoff <= 0:
        raise ValueError('Require positive radial cutoff')
    separation = 2 * mp.cosh(s / 2)
    distance = 2 * mp.asinh(separation / (2 * cutoff))
    return 2 * mp.pi * cutoff ** (-2 * mp.mpf(delta)) * green(distance, delta)


def integral_coefficient(delta, cutoff=None):
    delta = mp.mpf(delta)
    coefficient(delta)  # Domain check, not used to determine the integral.
    if cutoff is None:
        integrand = lambda s: (2 * mp.cosh(s / 2)) ** (-4 * delta - 2)
    else:
        integrand = lambda s: boundary_kernel(s, delta, cutoff)**2 / (4 * mp.cosh(s / 2)**2)
    # Reflection cancels the replica pair-count factor of 1/2.
    return mp.quad(integrand, [0, 1, 3, 8, 20])


def tail_bound(delta):
    rate = 2 * mp.mpf(delta) + 1
    return mp.exp(-20 * rate) / rate


@lru_cache(maxsize=None)
def replica_polynomial(p):
    if not isinstance(p, int) or p < 1 or p > 5:
        raise ValueError('Supported integer power p=1..5')
    z = sp.Symbol('z')
    # The residue is a finite exact convolution, with no sampled-data fit.
    regular_cosecant = sp.series((z / sp.sin(z))**(2 * p), z, 0, 2 * p).removeO().expand()
    residue = sum(
        (-1)**k * 2**(2*k) * sp.bernoulli(2*k) / sp.factorial(2*k)
        * (N**(2*k) - 1) * regular_cosecant.coeff(z, 2*(p-k))
        for k in range(1, p+1)
    )
    return sp.factor(-residue)


@lru_cache(maxsize=1)
def propagator_algebra():
    d, delta = sp.symbols('d delta', positive=True)
    g = sp.exp(-(delta - 1) * d) / (4 * sp.pi * sp.sinh(d))
    residual = sp.diff(g, d, 2) + 2 * sp.coth(d) * sp.diff(g, d) - delta * (delta - 2) * g
    residual = sp.simplify(sp.expand(residual.rewrite(sp.exp)))
    flux = sp.limit(-4 * sp.pi * sp.sinh(d)**2 * sp.diff(g, d), d, 0, dir='+')
    return dict(radial_equation_residual=str(residual), source_flux=str(flux))


def interval_case(radius_a, radius_b, separation, delta='1.5'):
    a, b, r = map(mp.mpf, (radius_a, radius_b, separation))
    if any(not mp.isfinite(v) for v in (a, b, r)) or min(a, b) <= 0 or r <= a + b:
        raise ValueError('Require separated intervals with positive radii')
    x = 4*a*b / (r*r - (a-b)**2)
    # Vacuum geodesic length L=2 log(length/UV); shared UV terms cancel.
    connected_minus_disconnected = 2 * mp.log((r-a-b)*(r+a+b)/(4*a*b))
    return dict(x=x, connected_minus_disconnected=connected_minus_disconnected,
                disconnected=connected_minus_disconnected > 0,
                leading_scalar_mi=coefficient(delta) * x**(2*mp.mpf(delta)))


def number(value):
    return mp.nstr(value, 45)


def calculate():
    receipts = source.sources()
    with mp.workdps(50):
        quadratures, replicas, regulated, intervals = [], [], [], []
        for delta in DIMENSIONS:
            exact = coefficient(delta)
            value = integral_coefficient(delta)
            with mp.workdps(70):
                refined = integral_coefficient(delta)
            quadratures.append(dict(delta=delta, coefficient=number(exact),
                integral=number(value), relative_error=number(abs(value/exact-1)),
                precision_change=number(abs(value-refined)), tail_bound=number(tail_bound(delta))))

        for p in (3, 4, 5):
            polynomial = replica_polynomial(p)
            target = sp.sqrt(sp.pi)*sp.gamma(p+1)/(4**(p+1)*sp.gamma(sp.Rational(2*p+3, 2)))
            derived = sp.diff(polynomial, N).subs(N, 1)/2**(2*p+1)
            cases = []
            for n in range(2, 13):
                direct = mp.fsum(mp.sin(mp.pi*j/n)**(-2*p) for j in range(1, n))
                expected = mp.mpf(str(polynomial.subs(N, n)))
                cases.append(dict(n=n, relative_error=number(abs(direct/expected-1))))
            replicas.append(dict(p=p, polynomial=str(polynomial), coefficient=str(derived),
                symbolic_difference=str(sp.simplify(derived-target)), direct_sums=cases))

        exact = coefficient('1.5')
        bias_coefficient = -6*coefficient('2')
        biases = []
        for cutoff in CUTOFFS:
            z = mp.mpf(cutoff)
            value = integral_coefficient('1.5', z)
            bias = value-exact
            biases.append(bias)
            regulated.append(dict(cutoff=cutoff, coefficient=number(value), bias=number(bias),
                relative_bias=number(bias/exact), predicted_bias=number(bias_coefficient*z*z),
                bias_coefficient_relative_error=number(abs(bias/(bias_coefficient*z*z)-1))))
        ratios = [number(biases[i]/biases[i+1]) for i in range(len(biases)-1)]

        for r in (8, 12, 20):
            row = interval_case(1, 1, r)
            scaled = interval_case(2, 2, 2*r)
            intervals.append(dict(radius_a=1, radius_b=1, separation=r,
                **{k: (v if isinstance(v, bool) else number(v)) for k, v in row.items()},
                scale_invariant=row == scaled, classical_mutual_information='0',
                finite_x_remainder_computed=False))

        algebra = propagator_algebra()
        checks = {
            'contour_gamma_coefficient': all(mp.mpf(r['relative_error']) < mp.mpf('1e-24') for r in quadratures),
            'quadrature_precision': all(mp.mpf(r['precision_change']) < mp.mpf('1e-40') for r in quadratures),
            'quadrature_tail_bound': all(mp.mpf(r['tail_bound'])/mp.mpf(r['coefficient']) < mp.mpf('1e-24') for r in quadratures),
            'replica_exact_coefficient': all(r['symbolic_difference'] == '0' for r in replicas),
            'replica_direct_sums': all(mp.mpf(c['relative_error']) < mp.mpf('1e-40') for r in replicas for c in r['direct_sums']),
            'propagator_equation_and_flux': algebra == dict(radial_equation_residual='0', source_flux='1'),
            'bulk_kernel_limit': all(b < 0 for b in biases) and all(abs(biases[i+1]) < abs(biases[i]) for i in range(3))
                                 and abs(biases[-1]/exact) < mp.mpf('2e-5'),
            'bulk_kernel_second_order_bias': all(mp.mpf('3.95') < mp.mpf(v) < mp.mpf('4.05') for v in ratios),
            'bulk_kernel_bias_prediction': all(mp.mpf(r['bias_coefficient_relative_error']) < mp.mpf('.002') for r in regulated),
            'disconnected_classical_branch': all(r['disconnected'] for r in intervals),
            'positive_scalar_estimate': all(mp.mpf(r['leading_scalar_mi']) > 0 for r in intervals),
            'scale_invariance': all(r['scale_invariant'] for r in intervals),
            'wrong_pair_count_rejected': abs(2*integral_coefficient('1.5')/exact-1) > mp.mpf('.9'),
            'wrong_replica_sign_rejected': -integral_coefficient('1.5') < 0,
        }

        return dict(status='KNOWN_LEADING_SCALAR_QUANTUM_MI_BENCHMARK',
            script_sha256=source.sha(Path(__file__)), protocol_sha256=source.sha(PROTOCOL),
            source_script_sha256=source.sha(Path(source.__file__)), sources=receipts,
            environment=dict(python=platform.python_version(), mpmath=mp.__version__, sympy=sp.__version__),
            quadratures=quadratures, replicas=replicas, propagator_algebra=algebra,
            regulated_bulk_kernel=regulated, cutoff_bias_ratios=ratios, interval_examples=intervals,
            primary_coefficient_exact='1/280', checks=checks, all_checks_pass=all(checks.values()),
            novel_physics=False, full_quantum_gravity=False, dynamical_calculation=False,
            direct_bulk_density_matrix_computed=False, finite_x_remainder_computed=False,
            independent_proof_of_replica_continuation=False,
            limitations=['Known leading scalar-sector coefficient, not a new prediction.',
                'Shared holographic and replica assumptions; independent arithmetic routes, not independent theories.',
                'Finite radial regulator checks the boundary kernel, not finite-cutoff mutual information.',
                'Scalar-sector result; no other fields, full string spectrum or microscopic CFT specified.',
                'No time evolution, renormalized single-interval entropy or QNEC correction computed.'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen report already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Exact static quantum benchmark replay differs')
        print('Exact static quantum benchmark replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(primary_coefficient=report['primary_coefficient_exact'],
                         checks=report['checks'], all_checks_pass=report['all_checks_pass']), indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Benchmark gate failed; report retained')


if __name__ == '__main__':
    main()
