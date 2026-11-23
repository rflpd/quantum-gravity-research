#!/usr/bin/env python3
"""Ward-residue cyclic amplitude with a separately reviewed regulated limit."""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
import math

import mpmath as mp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_polyakov_sources as archive
import holographic_mack_sources as mack_archive
from holographic_scalar_finite import constants, positive_sum, encode
from holographic_moving_fourpoint import verify_report

OUT = ROOT/'data/derived/holographic-polyakov-reconstruction-v1/report.json'
PROTOCOL = ROOT/'docs/holographic_polyakov_protocol_20261001.md'


def validate_count(count):
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        raise ValueError('Positive integer count required')


def weights(D, count):
    validate_count(count)
    if not math.isfinite(D) or D <= 1:
        raise ValueError('Finite physical D>1 required')
    D = mp.mpf(D)
    result = [mp.mpf(1)]
    for m in range(1, count):
        result.append(result[-1]*(m-D)**2/(m*(m+1)))
    return result


def stress_block(u, v, D=mp.mpf('1.5')):
    if not all(math.isfinite(x) and x > 0 for x in (u, v, D)) or D <= 1:
        raise ValueError('Positive u,v and D>1 required')
    u, v, D = map(mp.mpf, (u, v, D))
    if u >= (1+mp.sqrt(v))**2:
        raise ValueError('Stress root helper is restricted to its reviewed analytic disk')
    total = 1+u-v
    root = mp.sqrt(total**2-4*u)
    z, zb = (total+root)/2, (total-root)/2
    k = lambda x: x*x*mp.hyp2f1(2, 2, 4, x)
    return D*D/3*(k(z)+k(zb))


def stress_series(u, v, count, D=mp.mpf('1.5')):
    validate_count(count)
    if not all(math.isfinite(x) and x > 0 for x in (u, v, D)) or D <= 1:
        raise ValueError('Positive u,v and D>1 required')
    u, v, D = map(mp.mpf, (u, v, D))
    q = u/(1+mp.sqrt(v))**2
    if q >= 1:
        raise ValueError('Outside proven fixed-v stress series disk')
    leading = D*D/3*(1-v)**2*mp.hyp2f1(2, 2, 4, 1-v)
    value = leading
    for m in range(1, count+1):
        coefficient = (-4*D*D*mp.gamma(m)*mp.gamma(m+1)/mp.gamma(2*m+2)
                       * mp.hyp2f1(m, m+1, 2*m+2, 1-v))
        value += coefficient*u**m
    bound = 4*D*D*q**(count+1)/((count+1)*(1-q))
    return value, bound, leading


def regulated_pinch(u, v, h, omit_trace=False):
    if not all(math.isfinite(x) and x > 0 for x in (u, v, h)) or h >= .5:
        raise ValueError('Require u,v>0 and 0<h<1/2')
    u, v, h = map(mp.mpf, (u, v, h))
    D = mp.mpf('1.5')
    f = mp.hyp2f1(h, h, 2*h, 1-v)
    first = -h/2*mp.hyp2f1(h+1, h+1, 2*h+1, 1-v)
    second = h*(h+1)**2/(2*(2*h+1))*mp.hyp2f1(h+2, h+2, 2*h+2, 1-v)
    trace = 0 if omit_trace else 2*h*h*(h+1)/(2*h+1)*f
    barnes = mp.gamma(h)**4/mp.gamma(2*h)*(4*v*v*second+4*(1+h)*v*first+trace)
    d = 2+2*h
    normalization = d*(d-1)*mp.gamma(d+2)/(16*mp.gamma(1+d/2)**4)
    direct = 4*D*D/3*normalization*u**h*barnes
    closed = D*D/3*u**h*(1-v)**2*mp.hyp2f1(h+2, h+2, 2*h+4, 1-v)
    return direct, closed


@lru_cache(maxsize=1)
def mack_check():
    d, tau, s, t = sp.symbols('d tau s t')
    raw = 0
    for k in (0, 1):
        n = 2-2*k
        gegenbauer = 1 if k == 0 else -1/d
        for r in product(range(n+1), repeat=4):
            if sum(r) != n:
                continue
            r1, r2, r3, r4 = r
            multi = sp.factorial(n)/sp.prod(sp.factorial(x) for x in r)
            base = sp.Rational((-1)**(r1+r4), 2**n)*multi
            base *= (sp.rf((s+t)/2, r1)*sp.rf(-s/2, r2)
                     * sp.rf(-s/2, r3)*sp.rf((s+t)/2, r4))
            numerator = (sp.rf((tau-t)/2, k)*sp.rf((d-4-t-tau)/2, k)
                         * sp.rf((-d+tau+2)/2, k+r1+r2)
                         * sp.rf((-d+tau+2)/2, k+r3+r4))
            denominator = sp.rf(tau/2, k+r1+r3)*sp.rf(tau/2, k+r2+r4)
            raw += gegenbauer*base*numerator/denominator
    raw = sp.cancel(raw)
    lead = (tau+1)*(d-tau-3)*(d-tau-2)/(tau**2*(tau+2))
    if sp.cancel(sp.Poly(raw, s).coeff_monomial(s**2)-lead) != 0:
        raise AssertionError('Raw Mack leading coefficient differs from source audit')
    normalized = sp.cancel(raw/lead)
    conserved = sp.simplify(normalized.subs(tau, d-2))
    expected = s*(s+t)+(d-2)*t*(t+2)/(4*(d-1))
    if sp.simplify(conserved-expected) != 0:
        raise AssertionError('Conserved monic Mack polynomial failed')
    return dict(raw_leading_coefficient=str(lead),
                normalized_conserved=str(expected),
                unnormalized_conserved=str(sp.simplify(raw.subs(tau, d-2))),
                monic_conserved_residual='0')


def projection_algebra():
    D = sp.Rational(3, 2)
    q = sp.symbols('q', positive=True)
    J = sp.gamma(q)**4/sp.gamma(2*q)
    T = q*q*(q+1)/(2*(2*q+1))
    S = sp.gamma(2*D)/(D*D*(D+1)*sp.gamma(D)**2)
    derivative_S = -sp.gamma(2*D+2)/(2*D*D*sp.gamma(D+2)**2)
    prefactor = 8*D*D/sp.gamma(D)**2
    A = sp.simplify(prefactor*(J*T).subs(q, D)*S)
    derivative_A = sp.simplify(prefactor*(sp.diff(J*T, q).subs(q, D)*S
                                          +(J*T).subs(q, D)*derivative_S))
    finite = sp.simplify(-derivative_A-2*sp.EulerGamma*A)
    if A != sp.Rational(9, 4) or sp.simplify(finite+sp.Rational(93, 8)-18*sp.log(2)) != 0:
        raise AssertionError('Bare direct scalar projection failed')
    ratio = sp.simplify((sp.diff(J, q)/J).subs(q, D)+2*sp.EulerGamma)
    if sp.simplify(ratio-(5-8*sp.log(2))) != 0:
        raise AssertionError('Constant contact finite/log ratio failed')
    L = sp.symbols('L')
    K_cross = -2*D*D
    a_cross = -4*D*D+8*D*D/sp.gamma(D)**2*L
    b_polyakov = 2*D*(-2*D*D/sp.gamma(D)**2)*sp.gamma(2*D)/sp.gamma(D+1)**2
    contact_K = sp.simplify(-b_polyakov*J.subs(q, D))
    K_total = sp.simplify(-A+2*K_cross+contact_K)
    a_total = sp.expand_log(sp.simplify(finite+2*a_cross+contact_K*ratio), force=True)
    invariant = sp.expand_log(sp.simplify(a_total-ratio*K_total), force=True)
    if (K_total != -sp.Rational(21, 4)
            or sp.simplify(a_total-(sp.Rational(3, 8)+144*L/sp.pi-30*sp.log(2))) != 0
            or sp.simplify(invariant-(sp.Rational(213, 8)+144*L/sp.pi-72*sp.log(2))) != 0):
        raise AssertionError('Assembled scalar projection failed')
    return dict(K_bare_direct=str(-A), a_bare_direct=str(finite),
                K_bare_cross_each=str(K_cross), a_bare_cross_each=str(a_cross),
                K_bare_full=str(sp.simplify(-A+2*K_cross)), constant_contact_K=str(contact_K),
                constant_contact_ratio=str(ratio),
                K_polyakov=str(K_total), a_polyakov=str(a_total), invariant=str(invariant))


def cyclic_amplitude(S, T, D=mp.mpf('1.5'), count=64):
    ws = weights(D, count)
    D, S, T = mp.mpf(D), mp.mpc(S), mp.mpc(T)
    U = 4*D-S-T
    if not all(mp.isfinite(x) for x in (S, T, U)):
        raise ValueError('Finite Mellin variables required')
    A = -2*D*D/mp.gamma(D)**2
    result = mp.mpc(0)
    for m, w in enumerate(ws):
        if any(x == 2*m for x in (S, T, U)):
            raise ValueError('Mellin point is an exchange pole')
        for fixed, first, second in ((T, S, U), (S, U, T), (U, T, S)):
            x = fixed-2*D
            result += A*w*x*(x+2*m)*(1/(first-2*m)+1/(second-2*m))/2
    return result


def regulated_cyclic(S, T, epsilon, count=64):
    validate_count(count)
    if not math.isfinite(epsilon) or not 0 < epsilon < .5:
        raise ValueError('Require 0<epsilon<1/2')
    D, epsilon = mp.mpf('1.5'), mp.mpf(epsilon)
    S, T = mp.mpc(S), mp.mpc(T)
    U, d = 4*D-S-T, 2+epsilon
    if not all(mp.isfinite(x) for x in (S, T, U)):
        raise ValueError('Finite Mellin variables required')
    H = d/2
    B = d*(d-1)*mp.gamma(d+2)/(16*mp.gamma(1+d/2)**4)
    # An analytic regulator normalization with the required physical d=2 Ward limit.
    prefactor = (4*D*D/3)*(-2*B)/mp.gamma(D-epsilon/2)**2
    result, w = mp.mpc(0), mp.mpf(1)
    for m in range(count):
        tau = epsilon+2*m
        if any(x == tau for x in (S, T, U)):
            raise ValueError('Mellin point is a regulated exchange pole')
        if m:
            w *= (H-D+m-1)**2/(m*(H+m))
        for fixed, first, second in ((T, S, U), (S, U, T), (U, T, S)):
            s = fixed-2*D
            polynomial = s*(s+tau)+(d-2)*tau*(tau+2)/(4*(d-1))
            result += prefactor*w*polynomial*(1/(first-tau)+1/(second-tau))/2
    return result


def reduced_amplitude(S, T, D=mp.mpf('1.5'), count=64):
    ws = weights(D, count)
    D, S, T = mp.mpf(D), mp.mpc(S), mp.mpc(T)
    U = 4*D-S-T
    if not all(mp.isfinite(x) for x in (S, T, U)):
        raise ValueError('Finite Mellin variables required')
    if any(x == 2*m for m in range(count) for x in (S, T, U)):
        raise ValueError('Mellin point is an exchange pole')
    A = -2*D*D/mp.gamma(D)**2
    value = mp.mpc(0)
    for t, s in ((S, T-2*D), (T, U-2*D), (U, S-2*D)):
        value += A*s*(s+t)*sum(w/(t-2*m) for m, w in enumerate(ws))
    return value+2*D*A*sum(ws)


def algebra():
    D, s, t, m = sp.symbols('D s t m')
    average = (s*(s+2*m)+(-s-t)*(-s-t+2*m))/2
    residual = sp.expand(average-s*(s+t)-t*(t-2*m)/2)
    constant = 2*D*(2-D)*sp.gamma(2*D-1)/sp.gamma(D)**4
    at = sp.simplify(constant.subs(D, sp.Rational(3, 2)))
    if residual != 0 or at != 24/sp.pi**2:
        raise AssertionError('Cyclic contact algebra failed')
    return dict(cyclic_polynomial_residual=str(residual),
                difference_constant=str(constant), D_3_2_constant=str(at),
                K_polyakov='-21/4', K_minimal_comparison='-9/2',
                delta_K='-3/4', equivalent_delta_lambda='-12*pi',
                delta_a='-15/4 + 6*log(2)')


def coefficient_certificate():
    # Reuse the independently checked positive integral enclosure, not the old amplitude.
    B = positive_sum(64, 256)
    pi, log2 = constants(24)
    factor = (Q(9, 4)-Q(27, 16)*B[1], Q(9, 4)-Q(27, 16)*B[0])
    integral_term = (pi[0]*factor[0], pi[1]*factor[1])
    a = (Q(3, 8)+integral_term[0]-30*log2[1],
         Q(3, 8)+integral_term[1]-30*log2[0])
    invariant = (Q(213, 8)+integral_term[0]-72*log2[1],
                 Q(213, 8)+integral_term[1]-72*log2[0])
    gap = (Q(141, 8)+integral_term[0], Q(141, 8)+integral_term[1])
    return dict(a_polyakov=encode(a), invariant=encode(invariant),
                gap_from_formal=encode(gap), integral_B=encode(B),
                shared_Barnes_integral_certificate=True,
                independent_integration_algorithm=False)


def build():
    stress_rows, amplitude_rows, pinch_rows, limit_rows = [], [], [], []
    with mp.workdps(60):
        for u, v in (('.04', '.4'), ('.1', '1'), ('.08', '1.7')):
            u, v = mp.mpf(u), mp.mpf(v)
            exact = stress_block(u, v)
            for count in (4, 8):
                value, bound, leading = stress_series(u, v, count)
                error = abs(exact-value)
                if error > bound or abs(mp.im(exact)) > mp.mpf('1e-50'):
                    raise AssertionError('Independent stress expansion failed')
                stress_rows.append(dict(u=str(u), v=str(v), count=count,
                                        error=mp.nstr(error, 20), bound=mp.nstr(bound, 20),
                                        omitted_pinch_changes_answer=bool(leading != 0)))
        for h in ('.2', '.1', '.05'):
            for v in ('.4', '1', '2.2'):
                direct, closed = regulated_pinch(mp.mpf('.1'), mp.mpf(v), mp.mpf(h))
                if abs(direct-closed) > mp.mpf('1e-50'):
                    raise AssertionError('Complete shrinking-contour residue failed')
                missing, _ = regulated_pinch(mp.mpf('.1'), mp.mpf(v), mp.mpf(h), True)
                if abs(missing-closed) < 1:
                    raise AssertionError('Missing trace negative control unexpectedly passed')
                pinch_rows.append(dict(h=h, v=v, complete=mp.nstr(closed, 30),
                                       missing_trace=mp.nstr(missing, 30)))
        for reS, imS, reT, imT in (('.7', '.3', '1.1', '-.2'),
                                  ('.6', '-.4', '1.4', '.7'),
                                  ('1.3', '.2', '.9', '.5')):
            S, T = mp.mpc(reS, imS), mp.mpc(reT, imT)
            direct = cyclic_amplitude(S, T)
            reduced = reduced_amplitude(S, T)
            swapped = cyclic_amplitude(T, S)
            error = max(abs(direct-reduced), abs(direct-swapped))
            if error > mp.mpf('1e-50'):
                raise AssertionError('Cyclic assembly or permutation failed')
            amplitude_rows.append(dict(S=str(S), T=str(T), count=64,
                                       value_real=mp.nstr(direct.real, 30),
                                       value_imag=mp.nstr(direct.imag, 30)))
        S, T = mp.mpc('.7', '.3'), mp.mpc('1.1', '-.2')
        target = cyclic_amplitude(S, T)
        previous = None
        for epsilon in ('.01', '.001', '.0001'):
            error = abs(regulated_cyclic(S, T, mp.mpf(epsilon))-target)
            if previous is not None and error >= previous/5:
                raise AssertionError('Regulated cyclic amplitude did not approach d=2')
            limit_rows.append(dict(epsilon=epsilon, absolute_difference=mp.nstr(error, 25)))
            previous = error
        W = mp.gamma(3)/mp.gamma(mp.mpf('2.5'))**2
        tail = W-sum(weights(mp.mpf('1.5'), 64))
        if tail <= 0:
            raise AssertionError('Finite weight sum incorrectly treated as infinite')
    return dict(algebra=algebra(), mack=mack_check(), projection=projection_algebra(),
                coefficients=coefficient_certificate(), pinch_checks=pinch_rows,
                regulated_amplitude_checks=limit_rows,
                stress_checks=stress_rows, amplitude_checks=amplitude_rows,
                omitted_weight_sum=mp.nstr(tail, 25),
                sources=archive.sources()+mack_archive.sources(), protocol_sha256=sha(PROTOCOL),
                script_sha256=sha(ROOT/'scripts/holographic_polyakov_reconstruction.py'),
                argument_sha256=sha(ROOT/'docs/holographic_polyakov_argument_20261001.md'),
                limit_review_sha256=sha(ROOT/'docs/holographic_polyakov_limit_review_20261001.md'),
                residue_review_sha256=sha(ROOT/'docs/holographic_polyakov_residue_review_20261001.md'),
                exact_d2_residues_from_Ward_block=True,
                full_dimensionally_regulated_limit_verified=True,
                regulated_limit_scope='Channelwise inverse, locally uniform for positive u,v; not uniform at OPE endpoints',
                scalar_projection_shared_Barnes_method=True,
                prescription_is_minimal_action=False,
                physical_baseline_changed=False,
                numerical_rounding_certified=False,
                community_novelty_established=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Polyakov reconstruction replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['algebra'], indent=2))
    for key in ('a_polyakov', 'invariant', 'gap_from_formal'):
        value = result['coefficients'][key]
        print(key, value['decimal_lower'], value['decimal_upper'])
    print('Regulated channelwise limit reviewed; no finite-G or rounding certification')


if __name__ == '__main__':
    main()
