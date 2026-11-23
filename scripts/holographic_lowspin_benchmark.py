#!/usr/bin/env python3
"""Gravity-only low-spin source benchmark with an explicit d=2 boundary check."""

import argparse
from functools import lru_cache
import json
import math

import mpmath as mp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_lowspin_sources as archive
from holographic_radial_binding import binding
from holographic_moving_fourpoint import verify_report

OUT = ROOT / 'data/derived/holographic-lowspin-benchmark-v1/report.json'
ARGUMENT = ROOT / 'docs/holographic_lowspin_benchmark_argument_20261001.md'


def validate(D):
    if not math.isfinite(D) or D <= 1:
        raise ValueError('Require finite physical D>1, standard quantization')


def published_gravity(d, D):
    """Eq. (4.20), kappa^2 removed; d=2 is our gravity-only specialization."""
    validate(D)
    if not math.isfinite(d) or d < 2 or D <= d / 2:
        raise ValueError('Restrict to d>=2 and D>d/2 in this benchmark')
    d, D = mp.mpf(d), mp.mpf(D)
    return (-mp.pi**(-d / 2) * (D-d / 2) * mp.gamma(D+1)**2
            * mp.gamma(2*D-d / 2)
            / ((d-1)*mp.gamma(2*D)*mp.gamma(D-d / 2+1)**2))


def source_stress_integral(D):
    validate(D)
    D = mp.mpf(D)
    return mp.quad(lambda y: 2*D**2/mp.pi
                   * (D*y**(2*D-1)-y**(4*D-3)), [0, mp.mpf('.5'), 1])


@lru_cache(maxsize=1)
def identities():
    D, y = sp.symbols('D y', positive=True)
    source = (-sp.gamma(D+1)**2 * (D-1) * sp.gamma(2*D-1)
              / (sp.pi*sp.gamma(2*D)*sp.gamma(D)**2))
    number = -8*D**2*(D-1)/(2*D-1)
    htt = D/sp.pi
    hrr = D/sp.pi*(1-y**(2*D-2))
    first = y**3*sp.diff(hrr, y)/2-D/sp.pi*(1-D)*y**(2*D)
    second = y*sp.diff(y**2*htt, y)/2-y**2*hrr-D/sp.pi*y**(2*D)
    integral = 2*D**2/sp.pi*(sp.Rational(1, 2)-1/(4*D-2))
    checks = {
        'gamma_reduction': sp.simplify(8*sp.pi*source-number),
        'radial_field_equation': sp.simplify(first),
        'lapse_field_equation': sp.simplify(second),
        'source_contraction': sp.simplify(-4*sp.pi*integral-number),
        'center_regularity': sp.simplify(hrr.subs(y, 1)),
    }
    if any(value != 0 for value in checks.values()):
        raise AssertionError('Source benchmark symbolic identity failed')
    pair = -2*D**2*(2*D-3)/(4*D**2-1)
    return {
        'zero_residuals': {key: str(value) for key, value in checks.items()},
        'number_channel': str(number),
        'D_3_2': str(number.subs(D, sp.Rational(3, 2))),
        'real_pair_D_3_2': str(pair.subs(D, sp.Rational(3, 2))),
        'real_pair_D_2': str(pair.subs(D, 2)),
        'boundary_relative_htt_power': 2,
        'absolute_htt_boundary': 'D/pi, not zero',
    }


def row(D):
    validate(D)
    values = []
    for precision in (50, 80):
        with mp.workdps(precision):
            d = mp.mpf(str(D))
            published = 8*mp.pi*published_gravity(2, d)
            direct = -4*mp.pi*source_stress_integral(d)
            reduced = -8*d**2*(d-1)/(2*d-1)
            error = max(abs(published/reduced-1), abs(direct/reduced-1))
            if error > mp.mpf('1e-40'):
                raise AssertionError('Published formula and direct source contraction disagree')
            values.append(dict(dps=precision, published_G=mp.nstr(published, 35),
                               source_G=mp.nstr(direct, 35)))
    old = binding(D/2)
    direct_float = float(values[-1]['source_G'])
    if not math.isclose(direct_float, old['static_channel_G'], rel_tol=2e-11, abs_tol=0):
        raise AssertionError('Independent source and old number channel disagree')
    return dict(D=D, source_values=values, old_number_G=old['static_channel_G'],
                old_real_pair_G=old['pair_channel_G'],
                old_real_total_G=old['connected_binding_G'])


def build():
    return dict(
        identities=identities(), rows=[row(D) for D in (1.2, 1.5, 2., 2.5)],
        sources=archive.sources(), argument_sha256=sha(ARGUMENT),
        script_sha256=sha(ROOT/'scripts/holographic_lowspin_benchmark.py'),
        baseline_sha256=sha(ROOT/'data/derived/holographic-radial-binding-v1/report.json'),
        scope='Independent published gravity-only same-charge tree matrix element; local d=2 adaptation',
        independent_number_channel_benchmark=True,
        d2_extension_claimed_by_source=False,
        all_D_charged_equals_full_real=False,
        independent_real_pair_benchmark=False,
        independent_finite_OPE_benchmark=False,
        independent_full_entropy_benchmark=False,
        baseline_action_changed=False,
        numerical_rounding_certified=False,
        novelty_established=False,
        physical_UV_completion_established=False,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Low-spin benchmark replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['identities'], indent=2))
    print('Same-charge number channel only; no independent finite OPE or entropy benchmark')


if __name__ == '__main__':
    main()
