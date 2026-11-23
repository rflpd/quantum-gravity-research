"""Interval majorant for a direction-aware exterior response tail.

Continuous legs/collar only; no finite-ball or source quadrature certificate.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform

import mpmath
import numpy as np
from mpmath.ctx_iv import MPIntervalContext

from holographic_bulk_exterior_source_bound import (
    ROOT, CollarWeight, GAP, continuous_source_mass, encode_interval,
    exact_float, source_grid)
from holographic_bulk_exterior_radial_tail_bound import source_norm_bound
from holographic_bulk_exterior_tail_kernel import majorant_terms


def row(ctx, radius, ell, normalization, mass, constants, point, cutoff, kernel_c):
    if cutoff < 8:
        raise ValueError('This protocol requires D>=8.')
    z, x, y = [exact_float(ctx, v) for v in point]
    d = ctx.mpf(cutoff)
    ch = (ctx.exp(d)+ctx.exp(-d))/2
    length = ctx.sqrt(radius*z*ch)
    height = length
    rho = ctx.exp(-ctx.mpf(1)/2)
    centers = (1+rho)/(1-rho)
    b = centers+ctx.sqrt(x*x+y*y)
    ratios = [(s*s+z*z+length*length)/(2*s*z*ch) for s in (radius, height)]
    if (not all(v.b <= 1 for v in ratios) or length.a < (4*b).b
            or height.a < (2*radius).b or z.a <= radius.b):
        raise ValueError('Cylinder inclusion or source-separation condition failed.')
    n = ctx.sqrt(2*ctx.pi)/normalization
    a, bcoef, c = 4*n/ctx.pi, 8*n/ctx.pi, 24*n/ctx.pi
    fn = a*(height+radius)
    an = fn/2+bcoef*height+c*height*(height+radius)/length
    ff, af = constants['q_inf'], constants['q_inf']/2+height*constants['grad3_q_inf']
    def stress(f, gradient):
        return ((2+ctx.sqrt(3))*gradient**2+3*ctx.sqrt(3)*f*f/4)/ctx.sqrt(2)
    kn, kf = stress(fn, an), stress(ff, af)
    common = 2*mass*ctx.sqrt(ctx.ln(height/radius))
    near = common*kn*ctx.sqrt(ctx.pi/5)/length**5
    # A positive substitute avoids huge exponents/endpoints and never drops
    # the far Gaussian. The actual exponent is at least 1000 on this protocol.
    exponent = length*length/(16*ell*ell)
    if exponent.a < 1000:
        raise ValueError('Far-Gaussian exponent floor not established.')
    far = common*kf*ctx.sqrt(8*ctx.pi*ell*ell)*ctx.exp(-1000)
    slab = near+far
    deep = mass*constants['H']/(ctx.sqrt(6)*height**3)
    source_tail = ctx.sqrt(slab*slab+deep*deep)
    kernel_squared = ctx.pi*(z/radius)*kernel_c**2*ctx.exp(-3*d)*(
        (1+d)**2/3+2*(1+d)/9+ctx.mpf(2)/27)
    response = 16*ctx.pi*ctx.sqrt(kernel_squared)*source_tail
    return dict(point=list(point), cutoff=cutoff, L=encode_interval(length), Z=encode_interval(height),
                cylinder_endpoint_ratios=[encode_interval(v) for v in ratios],
                separation_ratio=encode_interval(length/(4*b)),
                gaussian_exponent=encode_interval(exponent), gaussian_exponent_floor=1000,
                near_slab_bound=encode_interval(near), far_slab_bound=encode_interval(far),
                deep_bound=encode_interval(deep), source_tail_bound=encode_interval(source_tail),
                kernel_tail_squared_bound=encode_interval(kernel_squared),
                orthonormal_response_bound=encode_interval(response),
                covariant_response_bound=encode_interval(response/z**2))


def evaluate(dps=50):
    ctx = MPIntervalContext()
    ctx.dps = dps
    q = CollarWeight(.04, .4, 36).normalization
    radius, eps, ell, normalization = [exact_float(ctx, v) for v in (.4, .04, .16, q)]
    bx, by, weights = source_grid(64, 128)
    center_squared = max(Fraction(float(x))**2+Fraction(float(y))**2 for x, y in zip(bx, by))
    rho = ctx.exp(-ctx.mpf(1)/2)
    if center_squared >= Fraction(102, 25)**2 or ((1+rho)/(1-rho)).a <= ctx.mpf(102)/25:
        raise ValueError('Stored source centers failed their independent enclosure.')
    mass64 = 2*sum((exact_float(ctx, v) for v in weights), ctx.mpf(0))
    c = max(v.b for v in majorant_terms(ctx.exp(-4)))/ctx.pi
    results = {}
    for label, mass in (('source64', mass64), ('continuous_measure_bound', continuous_source_mass(ctx))):
        _, constants = source_norm_bound(ctx, radius, eps, normalization, mass)
        rows = [row(ctx, radius, ell, normalization, mass, constants, point, d, c)
                for point in ((.8, .3, .4), (1., 0., 0.))
                for d in (8, 10, 12, 14, 16, 20, 24, 28, 32)]
        results[label] = dict(mass_bound=encode_interval(mass), rows=rows)
    return dict(interval_dps=dps,
                runtime=dict(python=platform.python_version(), numpy=np.__version__, mpmath=mpmath.__version__),
                radius=encode_interval(radius), epsilon=encode_interval(eps),
                ell=encode_interval(ell), gap=encode_interval(exact_float(ctx, GAP)),
                normalization=encode_interval(normalization),
                stored_center_squared_max=dict(numerator=str(center_squared.numerator), denominator=str(center_squared.denominator)),
                source64_array_sha256={name: hashlib.sha256(v.tobytes()).hexdigest()
                                       for name, v in zip(('bx', 'by', 'weights'), (bx, by, weights))},
                continuous_mass_panels=512, kernel_majorant_start=4,
                kernel_constant_bound=encode_interval(c), results=results,
                scope='Upper endpoints bound the omitted ideal-source exterior response per unit |G_N|. '
                      'Continuous capped Gaussian and raw/Q collar with recorded binary parameters. '
                      'Source64 and continuous source measure are separate. Positive far Gaussian retained '
                      'using exp(-1000), not rounded to zero. No finite-ball, source/collar/Gaussian quadrature '
                      'error, collar response, full metric, entropy, novelty or unification claim.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    report = evaluate()
    names = ['scripts/holographic_bulk_exterior_spatial_tail_bound.py',
             'tests/test_holographic_bulk_exterior_spatial_tail_bound.py',
             'docs/holographic_bulk_exterior_spatial_tail_review_20261015.md',
             'scripts/holographic_bulk_exterior_radial_tail_bound.py',
             'scripts/holographic_bulk_exterior_source_bound.py',
             'scripts/holographic_bulk_exterior_tail_kernel.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_collar_smear_transport.py']
    report['sha256'] = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(args.output)


if __name__ == '__main__':
    main()
