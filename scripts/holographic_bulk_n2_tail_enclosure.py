#!/usr/bin/env python3
"""Interval enclosure of the actual continuum source mass and distant tail."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import mpmath
from mpmath import iv

ROOT = Path(__file__).resolve().parents[1]


def mass_enclosure(panels):
    if panels < 2 or panels & (panels-1):
        raise ValueError('Use a power-of-two mesh for exact dyadic endpoints')
    total = iv.mpf(0)
    for k in range(panels):
        s = iv.mpf([2*k/panels, 2*(k+1)/panels])
        u = iv.exp(-2*s-1)
        angular = 8*iv.exp(-3*s-iv.mpf(3)/2)*(1+4*u+u*u)/(1-u)**5
        profile = iv.exp(-s-1/s-1/(2-s))
        total += (iv.mpf(2)/panels)*angular*profile
    return total


def record(value):
    # Preserve enclosing interval text; decimal display is not a point estimate.
    return str(value)


def calculate(panels, precision):
    iv.dps = precision
    start = time.monotonic()
    a, y0 = iv.sqrt(2)-1, iv.mpf(13)/100
    R, eps, ell = iv.mpf(2)/5, iv.mpf(1)/25, iv.mpf(4)/25
    r0 = 4*y0/iv.sqrt(3)
    z_norm = 1-iv.mpf(84)/625*iv.exp(-5)+iv.mpf(804)/625*iv.exp(-10)
    mass = mass_enclosure(panels)
    # All following expressions are envelopes, not identities for the source.
    radial_total = (iv.sqrt(iv.pi)/eps**iv.mpf('1.5')
        +15*iv.exp(-R/(2*eps))/(4*R*iv.sqrt(R/2)))/z_norm
    t0 = 2*r0/R-1
    cutoff = (1-t0)**3*(1+3*t0+6*t0*t0)
    w0 = iv.exp(-r0/eps)*cutoff/(eps*z_norm)
    sinh_outer = (R/r0-r0/R)/2
    outer = sinh_outer*w0/iv.sqrt(r0)
    ehalf = iv.exp(iv.mpf(1)/2)
    gap = (ehalf-1)/(ehalf+1)/2
    cap_t = (y0-gap)/gap
    cap = 1/(1+iv.exp(-(1/(1-cap_t)-1/cap_t)))
    # Conservative observation bounds, uniform r0<=r<=R.
    root_abs = iv.sqrt(2*a*y0)
    hp_upper = (1+a/root_abs)/2
    hp_lower = (a/root_abs-1)/2
    b_upper = a*a/(2*root_abs**3*hp_lower)
    obs_horizontal = (a+root_abs)/2+R*R*hp_upper*b_upper/2
    obs_height = R*hp_upper
    rows = []
    for Lint in (3, 4):
        L = iv.mpf(Lint)
        d = iv.sqrt(1-a*a/(L*L))
        far_hp = (1+1/d)/2
        far_b = a*a/(L**3*d**3)
        far_horizontal = L-a*a/(2*L*(1+d))-R*R*far_hp*far_b/2
        separation = far_horizontal-obs_horizontal
        if not bool(separation.a > 0):
            raise ValueError('No certified separation')
        cosh_distance = 1+separation**2/(2*obs_height*R*far_hp)
        sinh_distance = iv.sqrt(cosh_distance**2-1)
        exp_minus_half = 1/iv.sqrt(cosh_distance+sinh_distance)
        grad_envelope = exp_minus_half/(4*iv.pi*sinh_distance)*(iv.mpf(1)/2+cosh_distance/sinh_distance)
        gaussian_tail = iv.exp(-(L-a)**2/(4*ell*ell))
        tail = 2*iv.sqrt(2)*cap*mass*radial_total*outer*grad_envelope*gaussian_tail/(ell*ell)
        rows.append(dict(label_radius=Lint, separation_envelope=record(separation),
            green_gradient_envelope=record(grad_envelope), gaussian_tail_factor=record(gaussian_tail),
            coefficient_tail_envelope=record(tail)))
    return dict(panels=panels, precision=precision, mpmath_version=mpmath.__version__,
        mass_interval=record(mass), exact_radial_normalization=record(z_norm),
        radial_total_envelope=record(radial_total), outer_jacobi_envelope=record(outer),
        external_cap=record(cap), rows=rows, elapsed_seconds=time.monotonic()-start,
        scope='Continuum exact-profile far-label tail bound only. Upper endpoints bound magnitudes; lower endpoints of envelope expressions are not lower bounds on tail mass. No full coefficient sign or resolved/near-diagonal error certificate.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--panels', type=int, default=2048)
    parser.add_argument('--precision', type=int, default=40)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    out = ROOT/args.output
    if out.exists():
        raise SystemExit('Refusing report overwrite')
    result = calculate(args.panels, args.precision)
    paths = ['scripts/holographic_bulk_n2_tail_enclosure.py',
             'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_n2_coefficient_formula_review_20261030.md']
    result['input_sha256'] = {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('x') as handle:
        json.dump(result, handle, indent=2)
        handle.write('\n')
    print(json.dumps(result, indent=2))
