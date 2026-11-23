#!/usr/bin/env python3
"""First-order holographic QNEC and a finite-width shell consistency test."""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.integrate import quad
import sympy as sp

import holographic_qnec_sources as source


ROOT = source.ROOT
OUT = source.DERIVED/'report.json'
PROTOCOL = ROOT/'docs/holographic_qnec_protocol_20260930.md'
IMAGES = ('2412.13256v2-eq1.png', '1901.04499v2-eq4.png', '1901.04499v2-thin-shell.png')


@lru_cache(maxsize=16)
def gauss(order):
    return leggauss(order)


def sech2(x):
    e = np.exp(-2*abs(np.asarray(x)))
    return 4*e/(1+e)**2


def profile(v, a):
    t = np.tanh(a*v)
    s = sech2(a*v)
    return (1+t)/2, a*s/2, -a*a*s*t


def shell_intervals(l, t, lam, direction):
    radius = np.sqrt(l*l-2*direction*l*lam)/2
    phase = np.arctan2(lam/2, radius)
    ratio = (t+lam/2)/np.hypot(radius, lam/2)
    boundaries = [0., np.pi]
    if abs(ratio) < 1:
        angle = np.arcsin(ratio)
        for raw in (angle-phase, np.pi-angle-phase):
            boundaries.extend(v for shift in (-2*np.pi, 0., 2*np.pi) if 0 < (v := raw+shift) < np.pi)
    boundaries.sort()
    return [(a, b) for a, b in zip(boundaries[:-1], boundaries[1:])
            if t+lam*(1-np.cos((a+b)/2))/2-radius*np.sin((a+b)/2) > 0]


def area_variation(l, t, lam, direction, order=48, smooth_a=None):
    if l <= 0 or direction not in (-1, 1) or l*l-2*direction*l*lam <= 0:
        raise ValueError('Need a positive spacelike interval and null direction +/-1')
    radius = np.sqrt(l*l-2*direction*l*lam)/2
    intervals = shell_intervals(l, t, lam, direction) if smooth_a is None else list(zip(np.linspace(0, np.pi, 17)[:-1], np.linspace(0, np.pi, 17)[1:]))
    z, w = gauss(order)
    value = 0.
    for left, right in intervals:
        theta = (left+right)/2+(right-left)*z/2
        v = t+lam*(1-np.cos(theta))/2-radius*np.sin(theta)
        density = np.sin(theta)*(lam*np.sin(theta)/2-radius*np.cos(theta))**2/2
        M = 1. if smooth_a is None else profile(v, smooth_a)[0]
        value += (right-left)/2*np.sum(w*density*M)
    return float(value)


def finite_difference_gap(l, t, direction, h, order=48, smooth_a=None):
    values = [area_variation(l, t, j*h, direction, order, smooth_a) for j in (-2, -1, 0, 1, 2)]
    a, b, c, d, e = values
    first = (a-8*b+8*d-e)/(12*h)
    second = (-e+16*d-30*c+16*b-a)/(12*h*h)
    mass = float(t > 0) if smooth_a is None else profile(t, smooth_a)[0]
    return float(mass-second+4*direction/l*first)


def thin_gap(r, direction):
    if direction not in (-1, 1):
        raise ValueError('Invalid null direction')
    if not 0 < r < .5:
        if r == .5 and direction == 1:
            raise ValueError('Sharp inward kernel diverges at shell crossing')
        return 0.
    if direction == 1:
        return float(r*np.sqrt(1-4*r*r)*(1+r)+.5*np.sqrt((1+2*r)/(1-2*r)))
    return float((.5-r)*(1-2*r*r)*np.sqrt((1-2*r)/(1+2*r)))


def smooth_gap(l, t, a, direction, order=48):
    z, w = gauss(order)
    total = 0.
    edges = np.linspace(0., np.pi, 17)
    for left, right in zip(edges[:-1], edges[1:]):
        theta = (left+right)/2+(right-left)*z/2
        sn, cs = np.sin(theta), np.cos(theta)
        M, Mp, Mpp = profile(t-l*sn/2, a)
        v1, v2 = (1-cs+direction*sn)/2, sn/(2*l)
        J, J1, J2 = -l*cs/2, (sn+direction*cs)/2, cs/(2*l)
        b, b1, b2 = sn*J*J/2, sn*J*J1, sn*(J1*J1+J*J2)
        first = b1*M+b*Mp*v1
        second = b2*M+2*b1*Mp*v1+b*(Mpp*v1*v1+Mp*v2)
        total += (right-left)/2*np.sum(w*(second-4*direction/l*first))
    return float(profile(t, a)[0]-total)


def convolution_gap(l, t, a, direction, tolerance=1e-11):
    A, z = a*l, a*(t-l/2)
    high = np.sqrt(A/2)
    def integrand(w):
        if w == 0:
            return np.sqrt(A)*sech2(z)/2 if direction == 1 else 0.
        eta = w*w/A
        r = .5-eta
        if direction == 1:
            # This form avoids losing the distance to the singular endpoint.
            weighted_gap = w*r*2*np.sqrt(eta*(1-eta))*(1+r)+np.sqrt(A*(1-eta))/2
        else:
            weighted_gap = w*eta*(1-2*r*r)*np.sqrt(eta/(1-eta))
        return float(sech2(z+w*w)*weighted_gap)
    points = [np.sqrt(-z)] if 0 < -z < A/2 else None
    value, error = quad(integrand, 0., high, epsabs=tolerance, epsrel=tolerance, points=points, limit=200)
    return dict(value=float(value), quadrature_error_estimate=float(error))


def universal(z, tolerance=1e-12):
    def integral(power):
        return quad(lambda w: w**power*sech2(z+w*w), 0., np.inf,
                    epsabs=tolerance, epsrel=tolerance, limit=200)[0]
    return dict(inward=float(integral(0)/2), inward_first_correction=float(5*integral(2)/4),
                outward=float(integral(4)/2))


def high_precision_thin(ratio, direction):
    with mp.workdps(60):
        l, t = mp.mpf(2), mp.mpf(2)*mp.mpf(str(ratio))
        def area(lam):
            radius = mp.sqrt(l*l-2*direction*l*lam)/2
            phase = mp.atan2(lam/2, radius)
            angle = mp.asin((t+lam/2)/mp.sqrt(radius**2+lam**2/4))
            a, b = angle-phase, mp.pi-angle-phase
            def primitive(theta):
                sn, cs = mp.sin(theta), mp.cos(theta)
                return -lam**2*cs/8+lam**2*cs**3/24-lam*radius*sn**3/6-radius**2*cs**3/6
            return primitive(a)-primitive(0)+primitive(mp.pi)-primitive(b)
        actual = 1-mp.diff(area, 0, 2)+4*direction/l*mp.diff(area, 0)
        r = t/l
        if direction == 1:
            expected = r*mp.sqrt(1-4*r*r)*(1+r)+mp.sqrt((1+2*r)/(1-2*r))/2
        else:
            expected = (mp.mpf('.5')-r)*(1-2*r*r)*mp.sqrt((1-2*r)/(1+2*r))
        return dict(ratio=ratio, direction=direction, actual=mp.nstr(actual, 55),
                    error=mp.nstr(abs(actual-expected), 12))


def algebra():
    c, mu, d = sp.symbols('c mu d', positive=True)
    S = c*sp.log(sp.sinh(mu*d)/mu)/6
    stress = c*mu**2/6
    correct = sp.simplify(stress-sp.diff(S, d, 2)-6/c*sp.diff(S, d)**2)
    wrong = sp.simplify(stress-sp.diff(S, d, 2)+6/c*sp.diff(S, d)**2)
    vacuum = c*sp.log(d)/6
    vacuum_residual = sp.simplify(-sp.diff(vacuum, d, 2)-6/c*sp.diff(vacuum, d)**2)
    rho, M = sp.symbols('rho M', positive=True)
    bulk_z = rho/(1+M*rho*rho/4)
    gtt = -(1-M*bulk_z**2)*rho**2/bulk_z**2
    gxx = rho**2/bulk_z**2
    radial = sp.simplify(rho**2*sp.diff(bulk_z, rho)**2/(bulk_z**2*(1-M*bulk_z**2))-1)
    g2tt, g2xx = [sp.expand(sp.simplify(g)).coeff(rho, 2) for g in (gtt, gxx)]
    eta = sp.symbols('eta', positive=True)
    r = sp.Rational(1, 2)-eta
    fin = r*sp.sqrt(1-4*r*r)*(1+r)+sp.sqrt((1+2*r)/(1-2*r))/2
    fout = eta*(1-2*r*r)*sp.sqrt((1-2*r)/(1+2*r))
    incoming = sp.series(fin, eta, 0, 2)
    outgoing = sp.series(fout, eta, 0, 3)
    return dict(thermal_residual=str(correct), vacuum_residual=str(vacuum_residual),
                wrong_sign_residual=str(wrong), fg_radial_residual=str(radial),
                fg_g2_tt=str(g2tt), fg_g2_xx=str(g2xx),
                stress_tt=str(sp.simplify(c*g2tt/(12*sp.pi))),
                incoming_series=str(incoming), outgoing_series=str(outgoing),
                incoming_leading_residual=str(sp.simplify(sp.limit(sp.sqrt(eta)*fin, eta, 0)-sp.Rational(1, 2))),
                incoming_next_residual=str(sp.simplify(sp.limit((fin-1/(2*sp.sqrt(eta)))/sp.sqrt(eta), eta, 0)-sp.Rational(5, 4))),
                outgoing_leading_residual=str(sp.simplify(sp.limit(fout/eta**sp.Rational(3, 2), eta, 0)-sp.Rational(1, 2))))


def calculate():
    receipts = source.sources()
    identities = algebra()
    thermal = []
    for c in (6., 60.):
        for mu in (.5, 1.):
            for d in (.5, 2.):
                first = c*mu/6/np.tanh(mu*d)
                second = -c*mu*mu/(6*np.sinh(mu*d)**2)
                energy = c*mu*mu/6
                thermal.append(dict(c=c, mu=mu, d=d, correct=float(energy-second-6/c*first*first),
                                    wrong=float(energy-second+6/c*first*first)))
    thin = []
    for l in (2., 4.):
        for ratio in (-.1, .1, .25, .45, .55):
            for direction in (-1, 1):
                expected = thin_gap(ratio, direction)
                rows = [dict(relative_step=h, value=finite_difference_gap(l, l*ratio, direction, l*h))
                        for h in (.001, .0005, .00025)]
                quadrature = abs(area_variation(l, l*ratio, l*.00025, direction, 32)
                                 -area_variation(l, l*ratio, l*.00025, direction, 48))
                thin.append(dict(l=l, ratio=ratio, direction=direction, expected=expected, estimates=rows,
                                 error=abs(rows[-1]['value']-expected), area_quadrature_difference=quadrature))
    precision = [high_precision_thin(r, s) for r in (.1, .25, .45) for s in (-1, 1)]
    smooth, edge = [], []
    for A in (4., 16., 64.):
        for ratio in (-.1, .25, .5, .7):
            for direction in (-1, 1):
                smooth.append(smooth_case(2., 2*ratio, A/2, direction))
    coefficients = {str(z): universal(z) for z in (-1., 0., 1.)}
    for A in (16., 64., 256., 1024.):
        for z in (-1., 0., 1.):
            for direction in (-1, 1):
                row = smooth_case(2., 1+2*z/A, A/2, direction)
                coeff = coefficients[str(z)]
                scaled = row['convolution']/np.sqrt(A) if direction == 1 else A**1.5*row['convolution']
                leading = coeff['inward' if direction == 1 else 'outward']
                predicted = leading+coeff['inward_first_correction']/A if direction == 1 else leading
                row.update(A=A, z=z, scaled=float(scaled), leading=leading,
                           leading_relative_error=float(abs(scaled/leading-1)),
                           corrected_prediction=predicted, corrected_absolute_error=float(abs(scaled-predicted)))
                edge.append(row)
    with mp.workdps(60):
        precision_coefficients = {}
        for name, power, prefactor in (('inward', 0, mp.mpf('.5')), ('inward_first_correction', 2, mp.mpf('1.25')), ('outward', 4, mp.mpf('.5'))):
            exact = prefactor*mp.quad(lambda w: w**power/mp.cosh(w*w)**2, [0, 1, 2, mp.inf])
            precision_coefficients[name] = dict(value=mp.nstr(exact, 55),
                                                relative_error=float(abs(mp.mpf(coefficients['0.0'][name])/exact-1)))
    finite = []
    for z in (-1., 0., 1.):
        l, a, t = 2., 8., 1+z/8
        actual = smooth_gap(l, t, a, 1)
        finite.append(dict(z=z, direct=actual, estimates=[finite_difference_gap(l, t, 1, l*h, smooth_a=a) for h in (.001, .0005)]))
    rows = smooth+edge
    checks = dict(algebra=all(identities[k] == '0' for k in ('thermal_residual', 'vacuum_residual', 'fg_radial_residual',
                                                          'incoming_leading_residual', 'incoming_next_residual', 'outgoing_leading_residual')),
                  thermal=max(abs(r['correct']) for r in thermal) < 1e-11,
                  wrong_sign=min(r['wrong'] for r in thermal) > 0,
                  thin=max(r['error'] for r in thin) < 1e-6,
                  thin_precision=max(float(r['error']) for r in precision) < 1e-30,
                  theta_refinement=max(r['normalized_refinement'] for r in rows) < 1e-7,
                  convolution=max(r['normalized_difference'] for r in rows) < 1e-7,
                  adaptive_refinement=max(r['adaptive_refinement']/(1+abs(r['convolution'])) for r in rows) < 1e-7,
                  positivity=min(r['direct'] for r in rows) > -1e-10,
                  smooth_difference=max(abs(r['estimates'][-1]-r['direct']) for r in finite) < 1e-6,
                  edge=max(r['leading_relative_error'] for r in edge if r['A'] == 1024) < .03,
                  correction=all(r['corrected_absolute_error'] < abs(r['scaled']-r['leading']) for r in edge if r['A'] == 1024 and r['direction'] == 1),
                  coefficient_precision=max(r['relative_error'] for r in precision_coefficients.values()) < 1e-10)
    return dict(status='FIRST_ORDER_LARGE_C_HOLOGRAPHIC_SHELL_CONSISTENCY_NOT_NEW_PHYSICS',
                script_sha256=source.sha(Path(__file__)), source_script_sha256=source.sha(Path(source.__file__)),
                protocol_sha256=source.sha(PROTOCOL), sources=receipts,
                source_images={n: source.sha(source.DERIVED/n) for n in IMAGES},
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__, mpmath=mp.__version__),
                algebra=identities, thermal=thermal, thin=thin, high_precision_thin=precision,
                smooth=smooth, edge=edge, universal=coefficients, high_precision_universal=precision_coefficients,
                smooth_finite_difference=finite, checks={k: bool(v) for k, v in checks.items()},
                all_checks_pass=bool(all(checks.values())), novelty_established=False,
                finite_amplitude_remainder_bound=None, bulk_quantum_entropy_computed=False,
                limitations=['Derivative at zero shell amplitude, large-c leading HRT, not finite-amplitude uniform control.',
                             'No all-string/finite-c result or many-worlds inference.',
                             'Source sign/normalization inconsistencies are local checks, not author-confirmed errata.',
                             'Convolution and edge powers have not been established as novel beyond prior art.'])


def smooth_case(l, t, a, direction):
    coarse, fine = [smooth_gap(l, t, a, direction, order) for order in (32, 48)]
    convolution = convolution_gap(l, t, a, direction)
    refined = convolution_gap(l, t, a, direction, 1e-12)
    return dict(l=l, t=t, a=a, direction=direction, direct=fine, convolution=convolution['value'],
                normalized_difference=abs(fine-convolution['value'])/(1+abs(convolution['value'])),
                normalized_refinement=abs(fine-coarse)/(1+abs(fine)),
                adaptive_refinement=abs(convolution['value']-refined['value']),
                quadrature_error_estimate=convolution['quadrature_error_estimate'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('QNEC report already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Exact QNEC report replay differs')
        print('Exact QNEC report replay passed')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in ('checks', 'algebra', 'universal', 'high_precision_universal')}, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('QNEC gate failed; report retained')
