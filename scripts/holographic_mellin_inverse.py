#!/usr/bin/env python3
"""Pilot inverse Mellin reconstruction of the full AdS3 scalar tree exchange."""

from functools import lru_cache
import argparse
import json
import math

import numpy as np
import mpmath as mp
from scipy.special import gamma, loggamma

from entropy_remainder_bounds import ROOT, sha
from holographic_static_frequency import verify

OUT = ROOT / 'data/derived/holographic-mellin-inverse-v1/report.json'
SOURCE = ROOT / 'data/raw/holographic-exchange-audit-v1/1404.5625v1.pdf'
REFINED = dict(count=512, step=0.04, cutoff=10.)


def pole_weights(D, count, H=1):
    if (not all(math.isfinite(x) for x in (D, H)) or D <= 1
            or not 1 <= H < min(1.5, D) or not isinstance(count, int) or count < 1):
        raise ValueError('Require D>1, 1<=H<min(1.5,D), positive integer pole count')
    weights = np.ones(count)
    for m in range(1, count):
        weights[m] = weights[m-1]*(H-D+m-1)**2/(m*(H+m))
    return weights


def mellin_limit(s, t, D=1.5, count=256):
    weights = pole_weights(D, count)
    spectral = sum(w/(t-2*m) for m, w in enumerate(weights))
    return -2*D**2/gamma(D)**2*s*(s+t)*spectral-2*D**2*gamma(2*D-1)/gamma(D)**4


def leading_pole(v, D=1.5):
    if not math.isfinite(v) or v <= 0 or not math.isfinite(D) or D <= 1:
        raise ValueError('Require positive v and D>1')
    L = math.log(v)
    if abs(L) < 1e-3:
        value = L*L/6-L**4/360+L**6/15120-L**8/604800
    else:
        value = L/math.tanh(L/2)-2
    return 2*D**2*value


def continued_pole(u, v, D, H):
    if H == 1:
        return leading_pole(v, D)
    with mp.workdps(50):
        e, D, u, v = map(mp.mpf, (H-1, D, u, v))
        f = mp.hyp2f1(e, e, 2*e, 1-v)
        first = -e/2*mp.hyp2f1(e+1, e+1, 2*e+1, 1-v)
        second = e*(e+1)**2/(2*(2*e+1))*mp.hyp2f1(e+2, e+2, 2*e+2, 1-v)
        mack = 4*v*v*second+4*(1+e)*v*first+2*(1+e)*e*e/(1+2*e)*f
        return float(mp.pi**(-e)*D*D/mp.gamma(2+e)*u**e
                     *mp.gamma(e)**4/mp.gamma(2*e)*mack)


@lru_cache(maxsize=8)
def kernel(D=1.5, count=256, step=0.05, cutoff=8., contour=0.25, H=1):
    pole_weights(D, count, H)
    if not all(math.isfinite(x) for x in (step, cutoff, contour)):
        raise ValueError('Finite grid parameters required')
    if step <= 0 or cutoff <= 0 or not H-1 < 2*contour < min(1, D):
        raise ValueError('Require positive grid and H-1<2*contour<min(1,D)')
    n = math.ceil(cutoff/step)
    frequencies = step*np.arange(-n, n+1)
    sums = step*np.arange(-2*n, 2*n+1)
    alpha = contour+1j*frequencies
    t = 4*contour+2j*sums
    weights = pole_weights(D, count, H)
    S = sum(w/(t-2*(H-1+m)) for m, w in enumerate(weights))
    indices = np.arange(2*n+1)[:, None]+np.arange(2*n+1)[None, :]
    gamma_ab = np.exp(2*loggamma(alpha))
    gamma_c = np.exp(2*loggamma(D-2*contour-1j*sums))
    aH = (H-1)/(2*(2*H-1))
    W = gamma(H+1)*gamma(1-H+2*D)/gamma(D+1)**2
    T = 2*(H-1)*W+2*(H-D)**2*gamma(H+1)*gamma(2*D-H)/gamma(D+1)**2
    prefactor = -2*math.pi**(1-H)*D**2/(gamma(H+1)*gamma(D+1-H)**2)
    polynomial = -4*alpha[:, None]*alpha[None, :]+aH*(t*(t+2))[indices]
    amplitude = prefactor*(polynomial*S[indices]-aH*((t+2)*W+T)[indices])
    amplitude -= 2*math.pi**(1-H)*D**2*gamma(2*D-H)/(gamma(D)**2*gamma(D+1-H)**2)
    base = gamma_ab[:, None]*gamma_ab[None, :]*gamma_c[indices]*amplitude
    base *= step**2/(4*math.pi**2)
    return frequencies, base


def single_exchange(u, v, D=1.5, count=256, step=0.05, cutoff=8., contour=0.25, H=1):
    if not all(math.isfinite(x) and x > 0 for x in (u, v)):
        raise ValueError('Use positive finite Euclidean cross-ratios')
    frequencies, base = kernel(D, count, step, cutoff, contour, H)
    left = np.exp(1j*frequencies*math.log(u))
    right = np.exp(1j*frequencies*math.log(u/v))
    fixed = np.einsum('i,ij,j->', left, base, right)*u**(2*contour)*v**(-contour)
    if abs(fixed.imag) > 1e-9*max(1, abs(fixed.real)):
        raise ArithmeticError('Inverse Mellin integral unexpectedly complex')
    pole = continued_pole(u, v, D, H)
    return dict(fixed_contour=float(fixed.real), leading_pole=pole,
                total=float(fixed.real)+pole)


def full_exchange(z, D=1.5, **settings):
    if not math.isfinite(z) or not 0 < z < 1:
        raise ValueError('Require 0<z<1')
    u, v = z*z, (1-z)**2
    direct = single_exchange(u, v, D, **settings)['total']
    crossed = (u/v)**D*single_exchange(v, u, D, **settings)['total']
    annihilation = u**D*single_exchange(1/u, v/u, D, **settings)['total']
    return dict(z=z, direct=direct, crossed=crossed, third_pairing=annihilation,
                total=direct+crossed+annihilation)


def scalar_log_data(D):
    pole_weights(D, 1)
    S_at_2D = gamma(2*D)/(D*D*(D+1)*gamma(D)**2)
    barnes = gamma(D)**4/gamma(2*D)
    weighted = barnes*D*D*(D+1)/(2*(2*D+1))
    pair = -(8*D*D/gamma(D)**2*S_at_2D*weighted
             -2*D*D*gamma(2*D-1)/gamma(D)**4*barnes)
    number = -4*D*D+4*D*D/(2*D-1)
    return dict(D=D, S_at_2D=S_at_2D, pair_binding_G=pair,
                number_binding_G=number, full_log_z=2*(pair+number))


def entropy_coefficient(angle, nodes=48, **settings):
    if not math.isfinite(angle) or not 0 < angle < math.pi/2:
        raise ValueError('Require 0<interval half-angle<pi/2')
    if not isinstance(nodes, int) or nodes < 2:
        raise ValueError('Require at least two quadrature nodes')
    x, w = np.polynomial.legendre.leggauss(nodes)
    x, w = (x+1)/2, w/2
    A = math.sin(angle)**2
    return float(sum(weight*full_exchange(A*(1-point*point), **settings)['total']
                     for point, weight in zip(x, w))/2)


def entropy_pole_tail_bound(angle, count, contour=0.25):
    """Analytic D=1.5 pole-truncation bound; excludes quadrature and roundoff."""
    from holographic_fourpoint_entropy import power_moment
    if (not math.isfinite(angle) or not 0 <= angle < math.pi/2
            or not isinstance(count, int) or count < 2
            or not math.isfinite(contour) or not 0 < contour < 0.5):
        raise ValueError('Require 0<=a<pi/2, count>=2, 0<c<1/2')
    D, c, A = 1.5, contour, math.sin(angle)**2
    A0 = gamma(2*c)/2**(2*c)
    A2 = gamma(2*c+2)/2**(2*c+2)
    constant = gamma(D-2*c)**2*8*D*D/gamma(D)**2*A0*A2/(16*(count-1)**4)
    factor = power_moment(4*c)*A**(4*c)*(1-A)**(-2*c)
    factor += power_moment(2*D-2*c)*A**(2*D-2*c)*((1-A)**(4*c-2*D)+(1-A)**(-2*c))
    return constant*factor


def build():
    from holographic_fourpoint_entropy import stress_connected_G
    rows = []
    for z in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5):
        result = full_exchange(z, **REFINED)
        result['default_grid'] = full_exchange(z)['total']
        result['shifted_contour'] = full_exchange(z, contour=0.3, **REFINED)['total']
        result['crossed_reconstruction'] = (z/(1-z))**3*full_exchange(1-z, **REFINED)['total']
        if max(abs(result[key]-result['total']) for key in
               ('default_grid', 'shifted_contour', 'crossed_reconstruction')) > 2e-9:
            raise AssertionError('Full exchange refinement or crossing failed')
        rows.append(result)
    dimensional = [dict(H=H, z=z, value=full_exchange(z, H=H, **REFINED)['total'])
                   for H in (1.05, 1.01, 1.002, 1.0001, 1)
                   for z in (0.1, 0.3, 0.5)]
    logarithms = []
    previous = None
    for z in (0.03, 0.01, 0.003, 0.001, 0.0003, 0.0001):
        value = full_exchange(z, **REFINED)['total']
        normalized = (value-stress_connected_G(z))/z**3
        row = dict(z=z, full=value, normalized_scalar_part=normalized,
                   adjacent_log_slope=None if previous is None else
                   (normalized-previous[1])/math.log(z/previous[0]))
        logarithms.append(row)
        previous = (z, normalized)
    entropies = []
    for angle in (0.3, 0.15, 0.08, 0.04, 0.02):
        low = entropy_coefficient(angle, nodes=32, **REFINED)
        high = entropy_coefficient(angle, nodes=64, **REFINED)
        default = entropy_coefficient(angle, nodes=64)
        if abs(high-low) > 2e-11 or abs(high-default) > 2e-11:
            raise AssertionError('Entropy refinement failed')
        theta = 2*angle
        entropies.append(dict(half_angle=angle, Q1=high, nodes32=low,
                              default_mellin_grid=default,
                              scalar_scaled=(high-theta**4/40)/theta**6))
    return dict(rows=rows, dimensional_checks=dimensional, log_checks=logarithms,
                entropy_rows=entropies, analytic_rows=[scalar_log_data(D) for D in (1.2, 1.5, 2.5)],
                source_sha256=sha(SOURCE), settings=REFINED,
                scope='Full three-pairing renormalized tree correlator and combined static replica Q1 at D=1.5',
                scheme='Fixed physical dimension and unit two-point normalization; zero independent finite phi4',
                entropy_G_epsilon2_theta6_log='9/140', relative_entropy_log='-9/140',
                uses_binding_report_to_compute_correlator=False,
                full_three_pairing_correlator_evaluated=True,
                combined_replica_Q1_evaluated=True,
                ground_scalar_log_derived_from_mellin=True,
                direct_bulk_reduced_entropy_computed=False,
                termwise_QES_reconstruction=False, certified_total_quadrature_error=False,
                finite_G_remainder_controlled=False, novelty_established=False)


def verify_report(old, new):
    extra = ('dimensional_checks', 'log_checks', 'entropy_rows', 'analytic_rows')
    verify({k: v for k, v in old.items() if k not in extra},
           {k: v for k, v in new.items() if k not in extra})
    for key in extra:
        if key == 'log_checks':
            def numeric_rows(report):
                return dict(rows=[{k: v for k, v in r.items() if v is not None} for r in report[key]],
                            absent=[sorted(k for k, v in r.items() if v is None) for r in report[key]])
            verify(numeric_rows(old), numeric_rows(new))
        else:
            verify({'rows': old[key]}, {'rows': new[key]})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Mellin inverse replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['entropy_rows'], indent=2))
    print('Combined replica Q1 evaluated; direct bulk reduced entropy and finite-G remainder NOT computed')


if __name__ == '__main__':
    main()
