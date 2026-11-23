#!/usr/bin/env python3
"""Leading smooth-source ket in AdS3; no interval or order-G match implied."""

import argparse
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_moving_fourpoint import verify_report
import holographic_model_sources as archive

DELTA = mp.mpf('1.5')
A, GAP = mp.mpf(1), mp.mpf('.5')
OUT = ROOT/'data/derived/holographic-bulk-source-v1/report.json'
PROTOCOL = ROOT/'docs/holographic_bulk_source_protocol_20261001.md'
ARGUMENT = ROOT/'docs/holographic_bulk_source_argument_20261001.md'
COMPACT_PROTOCOL = ROOT/'docs/holographic_bulk_source_compact_protocol_20261001.md'


def index(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError('Require a nonnegative integer index')


def positive(*args):
    values = tuple(mp.mpf(x) for x in args)
    if any(not mp.isfinite(x) or x <= 0 for x in values):
        raise ValueError('Require finite positive parameters')
    return values


def coefficient(p, q):
    index(p)
    index(q)
    return mp.sqrt(mp.rf(DELTA, p)*mp.rf(DELTA, q)/(mp.factorial(p)*mp.factorial(q)))


def moment(energy, a=A, gap=GAP):
    energy, a, gap = positive(energy, a, gap)
    b = a+energy
    return 2*mp.exp(-energy*gap)*mp.besselk(1, 2*mp.sqrt(b))/mp.sqrt(b)


def moment_integral(energy, a=A, gap=GAP):
    energy, a, gap = positive(energy, a, gap)
    integrand = lambda s: mp.exp(-(a+energy)*s-1/s) if s else mp.mpf(0)
    return mp.exp(-energy*gap)*mp.quad(integrand, [0, .1, .3, 1, 3, 10, mp.inf])


def compact_moment(energy, length=2):
    energy, length = positive(energy, length)
    integrand = lambda s: (mp.exp(-(A+energy)*s-1/s-1/(length-s))
                           if 0 < s < length else mp.mpf(0))
    return mp.exp(-energy*GAP)*mp.quad(integrand, [0, length/4, length/2, 3*length/4, length])


def pair_kernel(first, second):
    p, q = first
    r, s = second
    for value in (p, q, r, s):
        index(value)
    if p-q+r-s:
        return mp.mpf(0)
    return -mp.sqrt(2)*coefficient(p, q)*coefficient(r, s)*moment(2*DELTA+p+q+r+s)


def radial_mode(n, ell, chi):
    index(n)
    index(ell)
    normalization = mp.sqrt(mp.factorial(n)*mp.gamma(n+ell+DELTA)/
                            (2*mp.pi*mp.gamma(n+ell+1)*mp.gamma(n+DELTA)))
    return ((-1)**n*normalization*mp.sin(chi)**ell*mp.cos(chi)**DELTA
            *mp.jacobi(n, ell, DELTA-1, mp.cos(2*chi)))


def mode_control(n, ell):
    index(n)
    index(ell)
    omega = DELTA+2*n+ell
    f = lambda chi: radial_mode(n, ell, chi)
    norm = 4*mp.pi*omega*mp.quad(lambda chi: mp.tan(chi)*f(chi)**2,
                               [0, mp.pi/4, mp.pi/2])
    normalization = mp.sqrt(mp.factorial(n)*mp.gamma(n+ell+DELTA)/
                            (2*mp.pi*mp.gamma(n+ell+1)*mp.gamma(n+DELTA)))
    boundary = mp.sqrt(2*mp.pi)*normalization*mp.rf(DELTA, n)/mp.factorial(n)
    errors = []
    for chi in (mp.mpf('.2'), mp.mpf('.7'), mp.mpf('1.2')):
        residual = (mp.diff(f, chi, 2)+mp.diff(f, chi)/(mp.sin(chi)*mp.cos(chi))
                    +(omega**2-ell**2/mp.sin(chi)**2-DELTA*(DELTA-2)/mp.cos(chi)**2)*f(chi))
        errors.append(abs(residual)/max(1, abs(f(chi))))
    return dict(n=n, ell=ell, norm_error=float(abs(norm-1)),
                boundary_error=float(abs(boundary/coefficient(n+ell, n)-1)),
                kg_residual=float(max(errors)))


def norm_term(k):
    index(k)
    weight = mp.mpf((k+1)*(k+2))/2
    return weight**2*moment(3+2*k)**2


def norm_tail(last, a=A, gap=GAP):
    index(last)
    a, gap = positive(a, gap)
    k = last+1
    eta = (mp.mpf(last+4)/(last+2))**2*mp.exp(-4*gap)
    if eta >= 1:
        raise ValueError('Choose a larger shell cutoff for the geometric bound')
    energy = 3+2*k
    weight = mp.mpf((k+1)*(k+2))/2
    first = weight**2*mp.exp(-2*energy*gap)/(a+energy)**2
    return first/(1-eta)


def angular_kernel(time):
    time, = positive(time)
    x = mp.exp(-2*time)
    return mp.exp(-3*time)*(1+4*x+x*x)/(1-x)**5


def boundary_norm(order, cutoff=10., compact=False):
    index(order)
    if order < 2 or not np.isfinite(cutoff) or cutoff <= 0:
        raise ValueError('Require quadrature order >=2 and positive finite cutoff')
    x, w = np.polynomial.legendre.leggauss(order)
    s, weights = cutoff*(x+1)/2, cutoff*w/2
    profile = np.exp(-float(A)*s-1/s)
    if compact:
        profile *= np.exp(-1/(cutoff-s))
    time = 2*float(GAP)+s[:, None]+s[None, :]
    z = np.exp(-2*time)
    kernel = np.exp(-3*time)*(1+4*z+z*z)/(1-z)**5
    return float((weights*profile) @ kernel @ (weights*profile))


def boundary_domain_tail(cutoff=10):
    cutoff, = positive(cutoff)
    x0 = mp.exp(-4*GAP)
    c = (1+4*x0+x0*x0)/(1-x0)**5
    return 2*c*mp.exp(-6*GAP)*mp.exp(-(A+3)*cutoff)/(A+3)**2


def fock_control(k):
    index(k)
    ordered, unordered, wrong = mp.mpf(0), mp.mpf(0), mp.mpf(0)
    for p in range(k+1):
        for q in range(k+1):
            first, second = (p, q), (k-p, k-q)
            amplitude = pair_kernel(first, second)
            ordered += amplitude**2/2
            if first <= second:
                unordered += amplitude**2/(2 if first == second else 1)
                wrong += amplitude**2
    expected = norm_term(k)
    return dict(k=k, ordered_error=float(abs(ordered/expected-1)),
                unordered_error=float(abs(unordered/expected-1)),
                wrong_identical_factor_error=float(abs(wrong/expected-1)))


def cayley_control():
    rows = []
    minimum_distance = mp.tanh(GAP/2)
    maximum_radius = 1/minimum_distance
    for tau in (mp.mpf('-.75'), mp.mpf('-1.25'), mp.mpf(-2)):
        for phi in (mp.mpf('.2'), mp.mpf('1.3'), mp.mpf(3), mp.mpf(5)):
            coord = tau+1j*phi
            z = mp.exp(coord)
            cayley = lambda value: -1j*(1+mp.exp(value))/(1-mp.exp(value))
            w = cayley(coord)
            omega = 2*abs(z)/abs(1-z)**2
            derivative = mp.diff(cayley, coord)
            s = -tau-GAP
            jc = mp.exp(-A*s-1/s-1/(2-s))/(2*mp.pi)
            plane = omega*jc
            invariant_error = abs(omega**2*plane*omega**(-3)/jc-1)
            wrong_error = abs(omega**2*(jc/omega)*omega**(-3)/jc-1)
            rows.append(dict(tau=float(tau), phi=float(phi),
                             derivative_error=float(abs(abs(derivative)/omega-1)),
                             source_weight_error=float(invariant_error),
                             wrong_inverse_weight_error=float(wrong_error),
                             distance_to_cut=float(-w.imag), distance_lower_bound=float(minimum_distance),
                             radius=float(abs(w)), radius_upper_bound=float(maximum_radius)))
    return rows


def compact_control():
    moments = [compact_moment(3+2*k) for k in range(33)]
    terms = [(mp.mpf((k+1)*(k+2))/2)**2*m*m for k, m in enumerate(moments)]
    total = mp.fsum(terms)
    shells = [dict(last=n, partial=mp.nstr(mp.fsum(terms[:n+1]), 42),
                   tail_bound=mp.nstr(norm_tail(n), 42),
                   observed_to_32=mp.nstr(mp.fsum(terms[n+1:]), 42)) for n in (4, 8, 16, 32)]
    quadrature = [dict(order=n, value=boundary_norm(n, cutoff=2., compact=True)) for n in (64, 96, 128)]
    ratios = [dict(energy=energy, compact_to_original=float(compact_moment(energy)/moment(energy)))
              for energy in (3, 5, 7, 11, 25)]
    return dict(norm_to_32=mp.nstr(total, 42), shells=shells, moment_ratios=ratios,
                boundary_quadrature=quadrature,
                boundary_relative_error=abs(quadrature[-1]['value']/float(total)-1),
                boundary_grid_change=abs(quadrature[-1]['value']/quadrature[-2]['value']-1),
                omitted_temporal_domain=0.,
                global_energy_first_derivative=0., affine_primary_energy_first_derivative=1.5)


def calculate():
    with mp.workdps(50):
        sources = archive.sources()
        moments = []
        for energy in (3, 5, 7, 11, 25):
            closed, direct = moment(energy), moment_integral(energy)
            moments.append(dict(energy=energy, value=mp.nstr(closed, 42),
                                relative_error=float(abs(direct/closed-1))))
        modes = [mode_control(n, ell) for n, ell in ((0, 0), (1, 0), (0, 1), (1, 2), (2, 0))]
        angular = []
        for time in (mp.mpf(1), mp.mpf('1.5'), mp.mpf(2)):
            direct = mp.quad(lambda phi: (2*(mp.cosh(time)-mp.cos(phi)))**(-3),
                             [0, mp.pi, 2*mp.pi])/(2*mp.pi)
            angular.append(dict(time=float(time), relative_error=float(abs(direct/angular_kernel(time)-1))))
        terms = [norm_term(k) for k in range(33)]
        total = mp.fsum(terms)
        shells = [dict(last=last, partial=mp.nstr(mp.fsum(terms[:last+1]), 42),
                       tail_bound=mp.nstr(norm_tail(last), 42),
                       observed_to_32=mp.nstr(mp.fsum(terms[last+1:]), 42))
                  for last in (4, 8, 16, 32)]
        quadrature = [dict(order=n, value=boundary_norm(n)) for n in (64, 96, 128)]
        finest_error = abs(quadrature[-1]['value']/float(total)-1)
        grid_change = abs(quadrature[-1]['value']/quadrature[-2]['value']-1)
        fock = [fock_control(k) for k in range(5)]
        first = pair_kernel((0, 0), (2, 2))/(coefficient(0, 0)*coefficient(2, 2))
        second = pair_kernel((1, 1), (1, 1))/coefficient(1, 1)**2
        range_error = abs(first/second-1)
        compact = compact_control()
        cayley = cayley_control()
        checks = dict(
            source_moments=max(r['relative_error'] for r in moments) < 1e-35,
            bulk_mode_normalization=max(max(r['norm_error'], r['boundary_error'], r['kg_residual']) for r in modes) < 1e-35,
            angular_average=max(r['relative_error'] for r in angular) < 1e-35,
            norm_tail_controls=all(mp.mpf(r['observed_to_32']) <= mp.mpf(r['tail_bound']) for r in shells),
            boundary_norm=finest_error < 1e-8,
            boundary_grid=grid_change < 1e-8,
            pair_normalization=max(max(r['ordered_error'], r['unordered_error']) for r in fock) < 1e-35,
            wrong_identical_factor_detected=fock[0]['wrong_identical_factor_error'] > .9,
            range_constraint=range_error < mp.mpf('1e-35'),
            wrong_range_rejected=abs(first/(mp.mpf('1.1')*second)-1) > mp.mpf('.05'),
            compact_moment_bound=all(0 < r['compact_to_original'] < 1 for r in compact['moment_ratios']),
            compact_norm_tail=all(mp.mpf(r['observed_to_32']) <= mp.mpf(r['tail_bound']) for r in compact['shells']),
            compact_boundary_norm=compact['boundary_relative_error'] < 1e-8,
            compact_boundary_grid=compact['boundary_grid_change'] < 1e-8,
            conformal_source_weight=max(max(r['derivative_error'], r['source_weight_error']) for r in cayley) < 1e-12,
            wrong_source_weight_detected=cayley[0]['wrong_inverse_weight_error'] > 1e-3,
            compact_support=all(r['distance_to_cut'] >= r['distance_lower_bound'] and r['radius'] <= r['radius_upper_bound'] for r in cayley))
        return dict(script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                    argument_sha256=sha(ARGUMENT), compact_protocol_sha256=sha(COMPACT_PROTOCOL),
                    source_receipts=sources,
                    parameters=dict(delta='3/2', a='1', gap='1/2', operator=':O^2:/sqrt(2)',
                                    angular_source_factor='1/(2*pi)'),
                    versions=dict(numpy=np.__version__, mpmath=mp.__version__),
                    moments=moments, modes=modes, angular=angular, shells=shells,
                    boundary_quadrature=quadrature, boundary_norm_relative_error=finest_error,
                    boundary_grid_relative_change=grid_change,
                    boundary_domain_tail=mp.nstr(boundary_domain_tail(), 42),
                    norm_to_32=mp.nstr(total, 42),
                    energy_moment_to_32=mp.nstr(mp.fsum((3+2*k)*term for k, term in enumerate(terms)), 42),
                    fock=fock, range_relative_error=float(range_error), compact=compact, cayley=cayley,
                    checks=checks,
                    all_checks_pass=all(checks.values()),
                    leading_source_tangent_finite_norm_proved=True,
                    leading_compact_plane_source_smooth=True,
                    continuum_reduced_tangent_matched=False, physical_order_G_matched=False,
                    selected_diagram_reproduced=False, full_interacting_source_constructed=False,
                    certified_floating_point_enclosure=False, new_physics=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen source report already exists')
    result = calculate()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Smooth source report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result['checks'], indent=2))
    print('Leading ket norm:', result['norm_to_32'])
    print('Boundary relative error:', result['boundary_norm_relative_error'])
    if not result['all_checks_pass']:
        raise AssertionError('Source gate failed; report retained')
    print('No reduced-tangent, gravitational-order or selected-diagram match yet')


if __name__ == '__main__':
    main()
