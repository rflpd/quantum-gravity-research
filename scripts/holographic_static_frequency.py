#!/usr/bin/env python3
"""Reproduce a known scalar mode shift from a static backreacted metric."""

import argparse
import json
import math

from scipy.integrate import quad

from entropy_remainder_bounds import ROOT, sha

OUT = ROOT / 'data/derived/holographic-static-frequency-v1/report.json'
SOURCE = ROOT / 'data/raw/holographic-citation-audit-v1/2107.07516v3.pdf'


def radial_terms(r, h):
    fmetric = 1 + r*r
    mode = fmetric**(-h)
    dmode = -2*h*r*fmetric**(-h-1)
    m2 = 4*h*(h-1)
    common = 2 - fmetric**(1-2*h)
    p1 = -8*h*r*common
    q1 = -8*h*m2*r*fmetric**(-2*h)
    w1 = 8*h*r*common/fmetric**2
    return (p1*dmode*dmode, q1*mode*mode,
            -(2*h)**2*w1*mode*mode, r/fmetric*mode*mode)


def frequency_shift(h):
    if not math.isfinite(h) or h <= 0.5:
        raise ValueError('Benchmark uses standard branch h > 1/2')
    integrals, errors = [], []
    for k in range(4):
        value, error = quad(lambda r: radial_terms(r, h)[k], 0, math.inf,
                            epsabs=2e-11, epsrel=2e-11, limit=250)
        integrals.append(value)
        errors.append(error)
    numerator = sum(integrals[:3])
    norm = integrals[3]
    return dict(h=h, radial_integrals=integrals, quadrature_error_estimates=errors,
                frequency_G_coefficient=numerator/(4*h*norm),
                exact_radial_norm=1/(4*h),
                published_frequency_G_coefficient=-32*h*h*(2*h-1)/(4*h-1),
                published_ADM_G_coefficient=-16*h*h*(2*h-1)/(4*h-1))


def build():
    rows = [frequency_shift(h) for h in (0.6, 0.75, 1.0, 1.25, 2.0)]
    for row in rows:
        if not math.isclose(row['frequency_G_coefficient'],
                            row['published_frequency_G_coefficient'],
                            rel_tol=2e-10, abs_tol=2e-10):
            raise AssertionError('Static frequency benchmark mismatch')
        if not math.isclose(row['radial_integrals'][3], row['exact_radial_norm'],
                            rel_tol=2e-10, abs_tol=2e-10):
            raise AssertionError('Radial norm mismatch')
    return dict(rows=rows, source_sha256=sha(SOURCE),
                observable='Coefficient of G in scalar frequency, NOT ADM mass or entropy',
                method='Radial Sturm-Liouville first variation; no fitted coefficient',
                scope='Fixed bare mass, standard branch, static primary mode; metric is published input',
                certified_quadrature=False, independently_reproduced_ADM=False,
                full_order_G_entropy=False, novelty_established=False)


def verify(old, new):
    metadata_old = {k: v for k, v in old.items() if k != 'rows'}
    metadata_new = {k: v for k, v in new.items() if k != 'rows'}
    if metadata_old != metadata_new or len(old['rows']) != len(new['rows']):
        raise AssertionError('Benchmark metadata differs')
    for a, b in zip(old['rows'], new['rows']):
        if a.keys() != b.keys():
            raise AssertionError('Benchmark schema differs')
        for key in a:
            av = a[key] if isinstance(a[key], list) else [a[key]]
            bv = b[key] if isinstance(b[key], list) else [b[key]]
            if len(av) != len(bv) or not all(math.isclose(x, y, rel_tol=2e-9,
                                                         abs_tol=2e-10)
                                            for x, y in zip(av, bv)):
                raise AssertionError('Benchmark value differs: '+key)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify(json.loads(OUT.read_text()), result)
        print('Static frequency benchmark replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    for row in result['rows']:
        print(row['h'], row['frequency_G_coefficient'],
              row['published_frequency_G_coefficient'])


if __name__ == '__main__':
    main()
