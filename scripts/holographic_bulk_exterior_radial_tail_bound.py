"""Interval exterior tail majorant for the continuous C2 radial smear.

No production report is written unless an explicit, new output path is given.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform

import mpmath
import numpy as np
from mpmath.ctx_iv import MPIntervalContext

from holographic_bulk_exterior_source_bound import (
    ROOT, CollarWeight, GAP, continuous_source_mass, encode_interval, exact_float,
    source_grid)
from holographic_bulk_exterior_tail_kernel import majorant_terms


def radial_moment_bounds(ctx, radius, epsilon, normalization):
    """Upper majorants for J1,J2,J3, already including exactly one 1/Q."""
    if not all(v.a > 0 for v in (radius, epsilon, normalization)):
        raise ValueError('Require strictly positive R, epsilon and Q intervals.')
    return tuple((2/radius)**k/normalization
                 +80*ctx.exp(-radius/(2*epsilon))/(epsilon*normalization*radius**3)
                 *(radius/2)**(4-k)/(4-k) for k in (1, 2, 3))


def source_norm_bound(ctx, radius, epsilon, normalization, mass):
    """Uniform stress L2 majorant; mass is the original two-cap source mass."""
    if mass.a < 0:
        raise ValueError('Require nonnegative source mass.')
    j1, j2, j3 = radial_moment_bounds(ctx, radius, epsilon, normalization)
    n, z = ctx.sqrt(2*ctx.pi), 2*radius
    qinf, q2 = n*j2/(2*ctx.pi), n*j1/ctx.sqrt(8*ctx.pi)
    ginf, g2 = ctx.sqrt(2)*n*j3/ctx.pi, n*ctx.sqrt(3/(8*ctx.pi))*j2
    finf, f2 = ctx.sqrt(z)*qinf, ctx.sqrt(z)*q2
    ainf, a2 = ctx.sqrt(z)*(qinf/2+z*ginf), ctx.sqrt(z)*(q2/2+z*g2)
    m = ((2+ctx.sqrt(3))*ainf*a2+3*ctx.sqrt(3)*finf*f2/4)/ctx.sqrt(2)
    # The deep constants use radial mass <=1/Q, independently of the J bounds.
    normal = n/normalization
    c0, d0 = 2*normal/ctx.pi, 2*normal/ctx.sqrt(8*ctx.pi)
    c1, d1 = 8*ctx.sqrt(2)*normal/ctx.pi, 4*normal*ctx.sqrt(3/(8*ctx.pi))
    h = ((2+ctx.sqrt(3))*(c0/2+c1)*(d0/2+d1)
         +3*ctx.sqrt(3)*c0*d0/4)/ctx.sqrt(2)
    slab = m*m*(radius**-2-z**-2)/2
    deep = h*h/(6*z**6)
    return mass*ctx.sqrt(slab+deep), dict(
        J1=j1, J2=j2, J3=j3, q_inf=qinf, q_L2=q2,
        grad3_q_inf=ginf, grad3_q_L2=g2, F_inf=finf, F_L2=f2,
        A_inf=ainf, A_L2=a2, M=m, H=h, Z=z,
        slab_squared=slab, deep_squared=deep)


def evaluate(dps=50):
    if isinstance(dps, bool) or not isinstance(dps, int) or dps < 20:
        raise ValueError('Require integer interval precision >=20 digits.')
    ctx = MPIntervalContext()
    ctx.dps = dps
    weight = CollarWeight(.04, .4, 36)
    radius, epsilon, normalization = [exact_float(ctx, v) for v in
                                       (.4, .04, weight.normalization)]
    weights = source_grid(64, 128)[2]
    mass64 = 2*sum((exact_float(ctx, v) for v in weights), ctx.mpf(0))
    mass_continuous = continuous_source_mass(ctx, 512)
    c = max(v.b for v in majorant_terms(ctx.exp(-4)))/ctx.pi
    results = {}
    for label, mass in (('source64', mass64),
                        ('continuous_measure_bound', mass_continuous)):
        bound, constants = source_norm_bound(ctx, radius, epsilon, normalization, mass)
        rows = []
        for observer in (.8, 1.):
            z = exact_float(ctx, observer)
            for cutoff in (8, 12, 16, 20, 24, 28, 32):
                d = ctx.mpf(cutoff)
                kernel_squared = (ctx.pi*(z/radius)*c*c*ctx.exp(-3*d)
                                  *((1+d)**2/3+2*(1+d)/9+ctx.mpf(2)/27))
                error = 16*ctx.pi*ctx.sqrt(kernel_squared)*bound
                rows.append(dict(observer_z=observer, cutoff=cutoff,
                                 orthonormal_response_bound=encode_interval(error),
                                 covariant_response_bound=encode_interval(error/z**2)))
        results[label] = dict(mass_bound=encode_interval(mass),
                             source_L2_bound=encode_interval(bound), rows=rows)
    return dict(interval_dps=dps, status='reviewed_partial_exterior_tail_majorant',
                runtime=dict(python=platform.python_version(), numpy=np.__version__,
                             mpmath=mpmath.__version__),
                source64_onecap_weights_sha256=hashlib.sha256(weights.tobytes()).hexdigest(),
                continuous_mass_panels=512, collar_order=36,
                radius=encode_interval(radius), epsilon=encode_interval(epsilon),
                ell=encode_interval(exact_float(ctx, .16)),
                gap=encode_interval(exact_float(ctx, GAP)),
                normalization=encode_interval(normalization),
                radial_mass_bound=encode_interval(1/normalization),
                kernel_majorant_start=4, kernel_constant_bound=encode_interval(c),
                constants={key: encode_interval(v) for key, v in constants.items()},
                results=results,
                scope='Upper endpoints bound analytic exterior tail majorants, per unit |G_N|. '
                      'Exact continuous capped-Gaussian legs and continuous raw(r)/Q collar; '
                      'Q is the stored binary CollarWeight(.04,.4,36) normalization. '
                      'Source64 and continuous source mass are separate targets. '
                      'No finite-ball quadrature, heat/cap/source approximation error, '
                      'collar contribution, full metric, entropy, novelty or unification claim. '
                      'The old H3 bound remains valid and frozen.')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--dps', type=int, default=50)
    args = parser.parse_args(argv)
    if args.output.exists():
        raise FileExistsError(args.output)
    report = evaluate(args.dps)
    names = ['scripts/holographic_bulk_exterior_radial_tail_bound.py',
             'tests/test_holographic_bulk_exterior_radial_tail_bound.py',
             'docs/holographic_bulk_exterior_radial_tail_bound_20261015.md',
             'scripts/holographic_bulk_exterior_source_bound.py',
             'scripts/holographic_bulk_exterior_tail_kernel.py',
             'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_exterior_tail_feasibility_20261015.md',
             'docs/holographic_bulk_exterior_source_bound_review_20261015.md']
    report['sha256'] = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
                        for name in names}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(args.output)


if __name__ == '__main__':
    main()
