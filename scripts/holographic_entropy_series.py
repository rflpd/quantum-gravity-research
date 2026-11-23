#!/usr/bin/env python3
"""Integrate the static tree entropy using beta and logarithmic-beta series."""

import argparse
from functools import lru_cache
import json
import math

import mpmath as mp
import numpy as np
from scipy.special import loggamma
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_mellin_error_budget import bounds, gamma_moment, moment
from holographic_mellin_inverse import OUT as PRIOR, kernel, REFINED
from holographic_static_frequency import verify

OUT = ROOT / 'data/derived/holographic-entropy-series-v1/report.json'


def validate(angle, terms):
    if (not math.isfinite(angle) or not 0 < angle < math.pi/6
            or not isinstance(terms, int) or terms < 2):
        raise ValueError('Pilot requires 0<a<pi/6 and at least two terms')


def beta_series(A, p, q, terms):
    p, q = np.broadcast_arrays(np.asarray(p, dtype=complex), np.asarray(q, dtype=complex))
    value = np.ones_like(p)
    term = np.ones_like(p)
    for n in range(terms-1):
        term *= (-q+n)*(p+1+n)/(p+1.5+n)*A/(n+1)
        value += term
    prefactor = np.exp(p*math.log(A)+0.5*math.log(math.pi)-math.log(4)
                       +loggamma(p+1)-loggamma(p+1.5))
    return prefactor*value


def rational_coefficients(expr, variable, count):
    num, den = map(lambda p: sp.Poly(p, variable), sp.fraction(sp.cancel(expr)))
    if den.nth(0) == 0:
        raise ValueError('Taylor expansion requires nonzero denominator at zero')
    coefficients = []
    for n in range(count):
        correction = sum(den.nth(k)*coefficients[n-k] for k in range(1, min(n, den.degree())+1))
        coefficients.append((num.nth(n)-correction)/den.nth(0))
    return coefficients


@lru_cache(maxsize=4)
def pole_coefficients(count):
    z = sp.symbols('z')
    shared = z**3*((1-z)**2+z**2)/(1-2*z)
    log_z = 9*(z**3/(1-z)**3*(z*z+1)/(z*z-1)-shared)
    log_one_minus = 9*(((1-z)**2+1)/((1-z)**2-1)+shared)
    constant = -9*(1+z**3/(1-z)**3+z**3)
    l = rational_coefficients(log_z, z, count)
    r = rational_coefficients(z*log_one_minus, z, count)
    c = rational_coefficients(constant, z, count)
    analytic = [c[n]-sum(r[k]/(n-k+1) for k in range(n+1)) for n in range(count)]
    return tuple(l), tuple(analytic)


def pole_entropy(angle, terms=64):
    validate(angle, terms)
    l, b = pole_coefficients(terms)
    with mp.workdps(60):
        A = mp.sin(mp.mpf(angle))**2
        total = mp.mpf(0)
        for n, (ln, bn) in enumerate(zip(l, b)):
            logarithm = mp.log(A)+mp.digamma(n+1)-mp.digamma(n+mp.mpf('1.5'))
            exact_l = mp.mpf(int(ln.p))/int(ln.q)
            exact_b = mp.mpf(int(bn.p))/int(bn.q)
            total += moment(n)*A**n*(exact_b+exact_l*logarithm)
        return float(total)


def series_tail_bounds(angle, terms=48, pole_terms=64, step=0.04, cutoff=10., contour=0.25):
    validate(angle, terms)
    validate(angle, pole_terms)
    if not all(math.isfinite(x) for x in (step, cutoff, contour)) or step <= 0 or cutoff <= 0 or not 0 < contour < 0.5:
        raise ValueError('Invalid Mellin grid')
    n_grid = math.ceil(cutoff/step)
    with mp.workdps(60):
        A, h, c = mp.sin(mp.mpf(angle))**2, mp.mpf(step), mp.mpf(contour)
        L, D = n_grid*h, mp.mpf('1.5')
        W = mp.gamma(2*D)/mp.gamma(D+1)**2
        C0 = 2*D*D*mp.gamma(2*D-1)/mp.gamma(D)**4
        P0 = 8*D*D*W/(mp.gamma(D)**2*min(4*c, 2-4*c))
        d0 = gamma_moment(c)+h*mp.gamma(c)**2/(2*mp.pi)
        d2 = gamma_moment(c, 2)+h*mp.gamma(c+1)**2/(2*mp.pi)
        lattice_norm = mp.gamma(D-2*c)**2*(P0*d0*d2+C0*d0*d0)

        def tail(real_power, B):
            ratio = A*max(1, (B+terms)/(terms+1))
            if ratio >= 1:
                raise ValueError('Too few series terms for this grid and angle')
            return (A**(real_power+terms)*moment(real_power+terms)
                    *mp.rf(B, terms)/mp.factorial(terms)/(1-ratio))

        B_direct = mp.sqrt((2*c)**2+(2*L)**2)
        B_cross = mp.sqrt((2*D-4*c)**2+(4*L)**2)
        beta_tail = lattice_norm*(tail(4*c, B_direct)+tail(2*D-2*c, B_cross)
                                  +tail(2*D-2*c, B_direct))
        R = mp.mpf('0.375')
        shared = R**3*(1+2*R+2*R*R)/(1-2*R)
        ML = 9*(R**3/(1-R)**3*(1+R*R)/(1-R*R)+shared)
        MB = 9*(((2+2*R+R*R)/(R*(2-R))+shared)*(-mp.log(1-R))
                +1+R**3/(1-R)**3+R**3)
        log_moment = -mp.log(A)-mp.digamma(pole_terms+1)+mp.digamma(pole_terms+mp.mpf('1.5'))
        pole_tail = (A/R)**pole_terms*moment(pole_terms)/(1-A/R)*(MB+ML*log_moment)
        return dict(beta_series_tail_bound=float(beta_tail), pole_series_tail_bound=float(pole_tail))


def entropy_series(angle, terms=48, pole_terms=64, count=512, step=0.04, cutoff=10., contour=0.25):
    validate(angle, terms)
    validate(angle, pole_terms)
    frequencies, base = kernel(1.5, count, step, cutoff, contour)
    alpha = contour+1j*frequencies[:, None]
    beta = contour+1j*frequencies[None, :]
    A = math.sin(angle)**2
    integrated = beta_series(A, 2*(alpha+beta), -2*beta, terms)
    integrated += beta_series(A, 3-2*beta, 2*(alpha+beta)-3, terms)
    integrated += beta_series(A, 3-2*alpha, -2*beta, terms)
    fixed = np.sum(base*integrated)
    if abs(fixed.imag) > 1e-10*max(1, abs(fixed.real)):
        raise ArithmeticError('Entropy unexpectedly complex')
    pole = pole_entropy(angle, pole_terms)
    return dict(half_angle=angle, Q1=float(fixed.real)+pole,
                fixed_contour=float(fixed.real), explicit_poles=pole,
                imaginary_residual=float(abs(fixed.imag)))


def build():
    prior = json.loads(PRIOR.read_text())
    rows = []
    for old in prior['entropy_rows']:
        angle = old['half_angle']
        row = entropy_series(angle)
        lower = entropy_series(angle, terms=32, pole_terms=40)
        if abs(row['Q1']-old['Q1']) > 2e-11 or abs(row['Q1']-lower['Q1']) > 2e-11:
            raise AssertionError('Analytic entropy integration disagrees with previous quadrature')
        row.update(series_tail_bounds(angle))
        error = bounds(angle)
        row['mellin_covered_error_bound'] = error['covered_error_bound']
        row['covered_exact_arithmetic_error_bound'] = (error['covered_error_bound']
                +row['beta_series_tail_bound']+row['pole_series_tail_bound'])
        row['prior_Gauss_Q1'] = old['Q1']
        row['lower_series_Q1'] = lower['Q1']
        rows.append(row)
    return dict(rows=rows, prior_report_sha256=sha(PRIOR), settings=REFINED,
                beta_terms=48, pole_terms=64,
                scope='Static D=1.5 tree Q1; exact-arithmetic bound includes analytic entropy integration',
                final_entropy_quadrature_eliminated=True,
                error_bounds_outward_rounded=False, floating_roundoff_bounded=False,
                certified_decimal_interval=False, physical_higher_G_remainder_bounded=False,
                novelty_established=False)


def verify_report(old, new):
    verify(old, new)
    for a, b in zip(old['rows'], new['rows']):
        for key in a:
            bound = 'bound' in key
            if not math.isclose(a[key], b[key], rel_tol=2e-12 if bound else 2e-8,
                                abs_tol=0 if bound else 1e-18):
                raise AssertionError('Entropy series value differs: '+key)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Entropy series replay NUMERICAL (not interval verification)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    for row in result['rows']:
        print(row['half_angle'], row['Q1'], row['covered_exact_arithmetic_error_bound'])
    print('Analytic entropy integration checked; floating roundoff and physical higher G NOT bounded')


if __name__ == '__main__':
    main()
