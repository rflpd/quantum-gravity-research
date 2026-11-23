#!/usr/bin/env python3
"""Check the d->2 pinched Mellin contour for the crossed number channel."""

import argparse
import json
import math
import warnings

import numpy as np
from scipy.integrate import IntegrationWarning, quad
from scipy.special import gamma, loggamma

from entropy_remainder_bounds import ROOT, sha
from holographic_static_frequency import verify

OUT = ROOT / 'data/derived/holographic-mellin-number-v1/report.json'
SOURCE = ROOT / 'data/raw/holographic-exchange-audit-v1/1404.5625v1.pdf'
COVARIANT = ROOT / 'data/derived/holographic-covariant-exchange-v1/report.json'


def pole_data(D, H, count):
    if not all(math.isfinite(x) for x in (D, H)) or not (D > 1 and 1 < H < min(1.5, D)):
        raise ValueError('Use D>1 and 1<H<min(1.5,D) near the d=2 limit')
    if not isinstance(count, int) or count < 1:
        raise ValueError('Positive integer pole count required')
    poles = 2*(H-1+np.arange(count))
    prefactor = -2*math.pi**(1-H)*D**2/(gamma(H+1)*gamma(D+1-H)**2)
    residues = np.empty(count)
    weight = 1.0
    for m in range(count):
        if m:
            weight *= (H-D+m-1)**2/(m*(H+m))
        mack = poles[m]*(H-1)*(poles[m]+2)/(2*(2*H-1))
        residues[m] = prefactor*mack*weight
    regular = -2*math.pi**(1-H)*D**2*gamma(2*D-H)/(gamma(D)**2*gamma(D+1-H)**2)
    return poles, residues, regular


def leading_pinch_residue(D, H):
    poles, residues, _ = pole_data(D, H, 1)
    t = poles[0]
    return float(residues[0]*gamma(t/2)**2*gamma(D-t/2)**2)


def contour_projection(D, H, count=256, real_part=1):
    poles, residues, regular = pole_data(D, H, count)
    if not math.isfinite(real_part) or not (0 < real_part < min(2, 2*D)) or abs(real_part-poles[0]) < 1e-10:
        raise ValueError('Contour must lie between gamma poles, below second exchange pole, and off first pole')

    def integrand(y):
        t = complex(real_part, y)
        amplitude = regular+np.sum(residues/(t-poles))
        weight = np.exp(2*loggamma(t/2)+2*loggamma(D-t/2))
        return float((amplitude*weight).real/math.pi)

    with warnings.catch_warnings():
        warnings.simplefilter('error', IntegrationWarning)
        first, first_error = quad(integrand, 0, 1, epsabs=2e-11, epsrel=2e-11, limit=300)
        tail, tail_error = quad(integrand, 1, np.inf, epsabs=2e-11, epsrel=2e-11, limit=300)
    crossed = real_part > poles[0]
    residue = leading_pinch_residue(D, H) if crossed else 0.0
    value = -first-tail+residue
    if not all(math.isfinite(x) for x in (value, first_error, tail_error)):
        raise ArithmeticError('Non-finite Mellin integral')
    return dict(D=D, H=H, pole_count=count, contour_real=real_part,
                projection=value, contour_integral=first+tail,
                crossed_residue=residue, quadrature_error_estimate=first_error+tail_error)


def limit_terms(D):
    if not math.isfinite(D) or D <= 1:
        raise ValueError('Require D>1')
    pinch = -4*D**2
    regular = 4*D**2/(2*D-1)
    return dict(D=D, pinch=pinch, regular=regular, total=pinch+regular)


def build():
    rows = [contour_projection(D, 1+eta, count, real_part)
            for D in (1.2, 1.5, 2.5)
            for eta in (0.05, 0.01, 0.002)
            for count, real_part in ((128, 1), (256, 1))]
    contour_checks = [contour_projection(1.5, 1.05, 256, c) for c in (0.05, 0.5, 1)]
    if max(row['projection'] for row in contour_checks)-min(row['projection'] for row in contour_checks) > 2e-9:
        raise AssertionError('Contour deformation and residue sign disagree')
    comparison = json.loads(COVARIANT.read_text())
    limits = []
    for h in (0.6, 0.75, 1, 1.25, 2):
        row = limit_terms(2*h)
        row['covariant_number_G'] = next(item['number_exchange_G'] for item in comparison['rows'] if item['h'] == h)
        if not math.isclose(row['total'], row['covariant_number_G'], rel_tol=2e-9, abs_tol=2e-9):
            raise AssertionError('Mellin limit differs from covariant number channel')
        limits.append(row)
    return dict(rows=rows, contour_checks=contour_checks, limit_comparisons=limits,
                source_sha256=sha(SOURCE), covariant_report_sha256=sha(COVARIANT),
                scope='Crossed single exchange at spin zero, identical external dimensions; G coefficient',
                notation='D=external scalar dimension, H=boundary_dimension/2; H is not scalar h',
                finite_sum_error_certified=False, full_identical_real_scalar_channels_projected=False,
                independent_bulk_entropy_computed=False, novelty_established=False)


def verify_report(old, new):
    extra = ('contour_checks', 'limit_comparisons')
    verify({k: v for k, v in old.items() if k not in extra},
           {k: v for k, v in new.items() if k not in extra})
    for key in extra:
        verify({'rows': old[key]}, {'rows': new[key]})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Mellin number-channel replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['limit_comparisons'], indent=2))
    print('Full identical-real-scalar projection: False; finite pole-sum error certified: False')


if __name__ == '__main__':
    main()
