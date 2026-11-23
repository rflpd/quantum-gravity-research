#!/usr/bin/env python3
"""Original local-quench state map and unfitted moving interaction constraints."""

import argparse
import json
import math
import warnings

import mpmath as mp
import numpy as np
from scipy.integrate import IntegrationWarning, quad
from scipy.special import digamma, hyp2f1

from entropy_remainder_bounds import ROOT, sha
import holographic_fourpoint_entropy as static
import holographic_moving_entropy as moving

OUT = ROOT/'data/derived/holographic-moving-fourpoint-v3/report.json'
PROTOCOL = ROOT/'docs/holographic_moving_fourpoint_protocol_20261001.md'


def angles(time, center, radius, alpha=1.):
    p = moving.parameters(time, center, radius, alpha)
    return float(p['plus']), float(p['minus'])


def mapped_pair(q, radius, alpha=1., reverse=False):
    if not all(math.isfinite(v) for v in (q, radius, alpha)) or not 0 < radius < alpha/2:
        raise ValueError('Require finite q and 0<R<alpha/2')
    xi = complex(-q, -alpha)
    w = -(radius+xi)/(radius-xi)
    pair = (w, w.conjugate())
    return pair[::-1] if reverse else pair


def modular_positions(pair, modular_time, inverse=False):
    if not math.isfinite(modular_time) or abs(modular_time) > 50:
        raise ValueError('Coordinate diagnostic requires finite |u|<=50')
    r = math.exp((-1 if inverse else 1)*2*math.pi*modular_time)
    w1, w2 = pair
    return w1, w2, -r*w1, -r*w2


def verify_modular_positions(plus, minus, modular_time):
    if not math.isfinite(modular_time) or abs(modular_time) > 50:
        raise ValueError('Coordinate diagnostic requires finite |u|<=50')
    residual = max(abs(points[j+2]/points[j]/(-math.exp(sign*2*math.pi*modular_time))-1)
                   for points,sign in ((plus,1),(minus,-1)) for j in (0,1))
    if residual > 1e-12:
        raise AssertionError('Incorrect chiral modular flow direction')
    return float(residual)


def cross_ratio(pair, modular_time, inverse=False):
    w1, w2, w3, w4 = modular_positions(pair, modular_time, inverse)
    return (w1-w2)*(w3-w4)/((w1-w3)*(w2-w4))


def project(plus, minus, callback):
    static.validate_angle(plus)
    static.validate_angle(minus)
    ap, am = math.sin(plus)**2, math.sin(minus)**2

    def integrand(x):
        value = callback(ap*(1-x*x), am*(1-x*x))/2
        if not math.isfinite(value):
            raise ArithmeticError('Non-finite moving correlator')
        return value

    with warnings.catch_warnings():
        warnings.simplefilter('error', IntegrationWarning)
        return quad(integrand, 0, 1, epsabs=1e-24, epsrel=2e-11, limit=300)


def free_connected(zp, zm, dimension=1.5):
    if (not math.isfinite(dimension) or dimension <= 1
            or not all(math.isfinite(z) and 0 <= z < 1 for z in (zp, zm))):
        raise ValueError('Require D>1 and 0<=z+,z-<1')
    return (zp*zm)**dimension+(zp*zm/((1-zp)*(1-zm)))**dimension


def free_appell(plus, minus, dimension=1.5):
    static.validate_angle(plus)
    static.validate_angle(minus)
    free_connected(0, 0, dimension)
    with mp.workdps(50):
        ap, am = mp.sin(plus)**2, mp.sin(minus)**2
        D = mp.mpf(dimension)
        J = mp.sqrt(mp.pi)*mp.gamma(2*D+1)/(4*mp.gamma(2*D+mp.mpf('1.5')))
        return float(J*(ap*am)**D*(1+mp.appellf1(2*D+1, D, D, 2*D+mp.mpf('1.5'), ap, am)))


def stress_connected(zp, zm):
    free_connected(zp, zm)
    return .75*(zp*zp*hyp2f1(2, 2, 4, zp)+zm*zm*hyp2f1(2, 2, 4, zm))


def scalar_log(plus, minus):
    static.validate_angle(plus)
    static.validate_angle(minus)
    product = (math.sin(plus)*math.sin(minus))**2
    if product == 0:
        return 0.
    return -4.5*static.power_moment(3)*product**1.5*(
        math.log(product)+2*(digamma(4)-digamma(4.5)))


def prediction(time, center, radius, alpha=1.):
    plus, minus = angles(time, center, radius, alpha)
    pp, pm = (center+time)**2+alpha**2, (center-time)**2+alpha**2
    return dict(stress_R4=(16*alpha**4/5)*radius**4*(pp**-4+pm**-4),
                scalar_R6_log_coefficient=-(144/35)*(2*alpha/math.sqrt(pp*pm))**6,
                scalar_log_projection=scalar_log(plus, minus),
                normalized_log_slope=-36/35)


def build():
    rows, coordinates = [], []
    for t, c in moving.SETTINGS:
        for radius in (.08, .04, .02):
            plus, minus = angles(t, c, radius)
            value, error = project(plus, minus, free_connected)
            spectral = [moving.bulk(t, c, radius, grid=g) for g in moving.relative.GRIDS[1:]]
            appell = free_appell(plus, minus)
            wrong = moving.bulk(t, c, radius, omit_tilt=True)
            symmetry = []
            for tp, cp, rp, alpha in ((-t,c,radius,1), (t,-c,radius,1), (2*t,2*c,2*radius,2)):
                symmetry.append(abs(project(*angles(tp,cp,rp,alpha), free_connected)[0]/value-1))
            row = dict(time=t, center=c, radius=radius, plus=plus, minus=minus,
                       Q0=value, appell_Q0=appell, spectral_Q0=spectral,
                       max_spectral_relative_error=max(abs(v/value-1) for v in spectral),
                       appell_relative_error=abs(appell/value-1), quadrature_error_estimate=error,
                       symmetry_relative_error=max(symmetry),
                       omitted_tilt_relative_error=abs(wrong/value-1), **prediction(t,c,radius))
            if (row['max_spectral_relative_error'] > 2e-8 or row['appell_relative_error'] > 1e-11
                    or row['symmetry_relative_error'] > 1e-12 or row['omitted_tilt_relative_error'] <= 1e-8):
                raise AssertionError('Moving state-map control failed')
            rows.append(row)
            for u in (-1., -.3, 0., .4, 1.):
                pp = mapped_pair(c+t,radius)
                pm = mapped_pair(c-t,radius,reverse=True)
                position_error = verify_modular_positions(
                    modular_positions(pp,u),modular_positions(pm,u,inverse=True),u)
                if u != 0:
                    try:
                        verify_modular_positions(modular_positions(pp,u),modular_positions(pm,u),u)
                    except AssertionError:
                        pass
                    else:
                        raise AssertionError('Wrong antiholomorphic flow was not rejected')
                actual = [cross_ratio(mapped_pair(c+t,radius),u),
                          cross_ratio(mapped_pair(c-t,radius,reverse=True),u,inverse=True)]
                expected = [math.sin(s)**2/math.cosh(math.pi*u)**2 for s in (plus,minus)]
                residual = max(abs(z/e-1) for z,e in zip(actual,expected))
                if residual > 1e-11:
                    raise AssertionError('Raw quench insertion cross-ratio mismatch')
                coordinates.append(dict(time=t,center=c,radius=radius,modular_time=u,
                                        relative_error=float(residual),position_error=position_error))
    a = angles(0.,0.,.04)[0]
    centered = abs(project(a,a,free_connected)[0]/static.project(a,static.free_connected)[0]-1)
    if centered > 1e-12:
        raise AssertionError('Static regression failed')
    return dict(rows=rows, coordinate_checks=coordinates, centered_relative_error=centered,
                protocol_sha256=sha(PROTOCOL),
                hashes={str(p.relative_to(ROOT)):sha(p) for p in (
                    ROOT/'scripts/holographic_moving_fourpoint.py',
                    ROOT/'scripts/holographic_moving_entropy.py',
                    ROOT/'scripts/holographic_fourpoint_entropy.py', moving.OUT)},
                scope='Original moving-quench affine-mixture Hessian mapping; unfitted interaction constraints',
                full_moving_interaction_evaluated=False, free_state_map_controls_passed=True,
                wrong_antiholomorphic_flow_rejected_at_positions=True,
                stress_R4_prediction_frozen=True, scalar_log_prediction_frozen=True,
                normalized_scalar_log_slope='-36/35', floating_roundoff_bounded=False,
                interacting_epsilon_remainder_bounded=False, finite_G_remainder_bounded=False,
                novelty_established=False)


def verify_report(old, new):
    def compare(a, b):
        if isinstance(a, (float, np.floating)) and isinstance(b, (float, np.floating)):
            if not math.isclose(a, b, rel_tol=2e-10, abs_tol=1e-18):
                raise AssertionError('Numeric report value changed')
            return
        if type(a) is not type(b):
            raise AssertionError('Report type changed')
        if isinstance(a, dict):
            if a.keys() != b.keys():
                raise AssertionError('Report keys changed')
            for key in a:
                compare(a[key], b[key])
        elif isinstance(a, list):
            if len(a) != len(b):
                raise AssertionError('Report length changed')
            for x, y in zip(a, b):
                compare(x, y)
        elif a != b:
            raise AssertionError('Report metadata changed')
    compare(old, new)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print('Free moving mapping maximum relative difference:',
          max(r['max_spectral_relative_error'] for r in result['rows']))
    print('Frozen scalar slope:', result['normalized_scalar_log_slope'])
    print('Interacting moving result not yet evaluated in this report')


if __name__ == '__main__':
    main()
