"""Interval evaluation of a conservative exterior tail majorant.

The bound is for the ideal continuous capped-Gaussian legs with explicitly
recorded parameters. Finite quadrature errors are NOT bounded by this report.
"""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import platform

import mpmath
import numpy as np
from mpmath.ctx_iv import MPIntervalContext

from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_exterior_tail_kernel import majorant_terms
from holographic_bulk_heat_preparation import GAP
from holographic_bulk_metric import source_grid

ROOT = Path(__file__).resolve().parents[1]


def exact_float(ctx, value):
    numerator, denominator = float(value).as_integer_ratio()
    return ctx.mpf(numerator)/denominator


def encode_interval(value):
    """Store exact binary endpoints as rationals, not rounded display text."""
    ends = []
    for sign, mantissa, exponent, _ in value._mpi_:
        fraction = Fraction((-1 if sign else 1)*mantissa)
        fraction *= Fraction(2)**exponent
        ends.append(dict(numerator=str(fraction.numerator), denominator=str(fraction.denominator)))
    return dict(display=str(value), lower=ends[0], upper=ends[1])


def cap_derivative_bounds(ctx, gap):
    polynomials = ({0: 4, 2: 1}, {0: 32, 2: 8, 3: 2, 4: 1},
                   {0: 352, 2: 96, 3: 24, 4: 18, 5: 6, 6: 1})
    bounds = [ctx.mpf(1)]
    for order, coefficients in enumerate(polynomials, 1):
        value = ctx.mpf(0)
        for power, coefficient in coefficients.items():
            peak = max(power, 2)
            value += coefficient*peak**power*ctx.exp(-peak)
        bounds.append(ctx.exp(2)*value/(gap/2)**order)
    return bounds


def sobolev_bounds(ctx, ell, gap):
    cap = cap_derivative_bounds(ctx, gap)
    def gaussian_norm(a, b):
        numerator = math.factorial(2*a)*math.factorial(2*b)
        denominator = 4**(a+b)*math.factorial(a)*math.factorial(b)
        return ctx.sqrt(ctx.mpf(numerator)/denominator/(4*ctx.pi*ell**(2*(a+b)+2)))
    def derivative(a, b):
        return sum((math.comb(b, j)*cap[j]*gaussian_norm(a, b-j) for j in range(b+1)), ctx.mpf(0))
    norms = []
    for n in range(4):
        squared = ctx.mpf(0)
        for a in range(n+1):
            for b in range(n-a+1):
                multiplier = math.factorial(n)//(math.factorial(a)*math.factorial(b)*math.factorial(n-a-b))
                squared += multiplier*derivative(a, b)**2
        norms.append(ctx.sqrt(squared))
    return norms


def source_norm_bound(ctx, ell, gap, radius, mass, radial_mass):
    norms = sobolev_bounds(ctx, ell, gap)
    normal = ctx.sqrt(2*ctx.pi)*radial_mass
    u0, u1 = [normal*norms[n]/(2*ctx.sqrt(ctx.pi)) for n in (2, 3)]
    v0, v1 = [normal*norms[n] for n in (0, 1)]
    z = 2*radius
    finf, f2 = ctx.sqrt(z)*u0, ctx.sqrt(z)*v0
    ainf = ctx.sqrt(z)*(u0/2+z*ctx.sqrt(2)*u1)
    a2 = ctx.sqrt(z)*(v0/2+z*ctx.sqrt(2)*v1)
    m = ((2+ctx.sqrt(3))*ainf*a2+3*ctx.sqrt(3)*finf*f2/4)/ctx.sqrt(2)
    c0, d0 = 2*normal/ctx.pi, 2*normal/ctx.sqrt(8*ctx.pi)
    c1, d1 = 8*ctx.sqrt(2)*normal/ctx.pi, 4*normal*ctx.sqrt(3/(8*ctx.pi))
    h = ((2+ctx.sqrt(3))*(c0/2+c1)*(d0/2+d1)+3*ctx.sqrt(3)*c0*d0/4)/ctx.sqrt(2)
    bound = mass*ctx.sqrt(m*m*(radius**-2-z**-2)/2+h*h/(6*z**6))
    return bound, norms


def continuous_source_mass(ctx, panels=512):
    """Enclose the original two-cap mass, integrating phi analytically.

    Mean (a+b*cos(phi))^-3 = (2*a^2+b^2)/(2*(a^2-b^2)^(5/2)).
    Positive monotone factors give interval Riemann bounds in v, including
    the flat endpoint limits of exp(-v-1/v-1/(2-v)). No fitted quadrature.
    """
    if isinstance(panels, bool) or not isinstance(panels, int) or panels < 1:
        raise ValueError('Require a positive integer panel count.')
    width = ctx.mpf(2)/panels
    lower, upper = ctx.mpf(0), ctx.mpf(0)
    def angular(rho):
        return 8*rho**3*(1+4*rho**2+rho**4)/(1-rho**2)**5
    for index in range(panels):
        lo, hi = index*width, (index+1)*width
        jupper = ctx.exp(-lo-1/hi-1/(2-lo))
        jlower = ctx.mpf(0) if index in (0, panels-1) else ctx.exp(-hi-1/lo-1/(2-hi))
        lower += 2*width*jlower*angular(ctx.exp(-hi-ctx.mpf(1)/2))
        upper += 2*width*jupper*angular(ctx.exp(-lo-ctx.mpf(1)/2))
    return ctx.mpf([lower.a, upper.b])


def evaluate(dps=50):
    ctx = MPIntervalContext()
    ctx.dps = dps
    weight = CollarWeight(.04, .4, 36)
    ell, gap, radius = [exact_float(ctx, x) for x in (.16, GAP, .4)]
    normalization = exact_float(ctx, weight.normalization)
    # cutoff<=1 implies integral raw <=1, without assuming quadrature mass=1.
    radial_mass = 1/normalization
    source_weights = source_grid(64, 128)[2]
    discrete_mass = 2*sum((exact_float(ctx, v) for v in source_weights), ctx.mpf(0))
    continuous_mass_bound = continuous_source_mass(ctx)
    c = max(v.b for v in majorant_terms(ctx.exp(-4)))/ctx.pi
    results = {}
    for label, mass in (('source64', discrete_mass), ('continuous_measure_bound', continuous_mass_bound)):
        bound, norms = source_norm_bound(ctx, ell, gap, radius, mass, radial_mass)
        rows = []
        for observer in (.8, 1.):
            z = exact_float(ctx, observer)
            for cutoff in (8, 12, 16, 20, 24, 28, 32):
                d = ctx.mpf(cutoff)
                kernel_squared = ctx.pi*(z/radius)*c*c*ctx.exp(-3*d)*((1+d)**2/3+2*(1+d)/9+ctx.mpf(2)/27)
                error = 16*ctx.pi*ctx.sqrt(kernel_squared)*bound
                rows.append(dict(observer_z=observer, cutoff=cutoff,
                                 orthonormal_response_bound=encode_interval(error),
                                 covariant_response_bound=encode_interval(error/z**2)))
        results[label] = dict(mass_bound=encode_interval(mass), source_L2_bound=encode_interval(bound),
                              capped_gaussian_sobolev_bounds=[encode_interval(v) for v in norms], rows=rows)
    return dict(interval_dps=dps,
                runtime=dict(python=platform.python_version(), numpy=np.__version__, mpmath=mpmath.__version__),
                source64_onecap_weights_sha256=hashlib.sha256(source_weights.tobytes()).hexdigest(),
                continuous_mass_panels=512,
                ell=encode_interval(ell), gap=encode_interval(gap),
                radius=encode_interval(radius), normalization=encode_interval(normalization),
                radial_mass_bound=encode_interval(radial_mass), kernel_majorant_start=4,
                kernel_constant_bound=encode_interval(c), results=results,
                scope='Analytic exterior tail majorant with interval evaluation; upper endpoints bound the majorant. '
                      'Original source64 weights or a separate continuous-measure mass bound. '
                      'Ideal continuous heat/cap legs with recorded binary parameters and collar normalization. '
                      'No finite-ball quadrature, heat/cap/source approximation error, collar contribution, '
                      'full metric, entropy, novelty or unification claim.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    report = evaluate()
    names = ['scripts/holographic_bulk_exterior_source_bound.py',
             'scripts/holographic_bulk_exterior_tail_kernel.py',
             'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_exterior_tail_feasibility_20261015.md',
             'docs/holographic_bulk_exterior_source_bound_review_20261015.md',
             'tests/test_holographic_bulk_exterior_source_bound.py',
             'tests/test_holographic_bulk_exterior_tail_kernel.py']
    report['sha256'] = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(args.output)


if __name__ == '__main__':
    main()
