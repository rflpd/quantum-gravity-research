#!/usr/bin/env python3
"""Exact-arithmetic Mellin error bounds, evaluated with high-precision arithmetic."""

import argparse
import json
import math

import mpmath as mp

from entropy_remainder_bounds import ROOT, sha
from holographic_mellin_inverse import OUT as PRIOR, entropy_pole_tail_bound

OUT = ROOT / 'data/derived/holographic-mellin-error-budget-v1/report.json'
REVIEW = ROOT / 'docs/holographic_mellin_inverse_review_20261001.md'


def moment(p):
    return mp.sqrt(mp.pi)*mp.gamma(p+1)/(4*mp.gamma(p+mp.mpf('1.5')))


def gamma_moment(a, increment=0):
    return mp.gamma(2*a+increment)/2**(2*a+increment)


def spatial_bound(A, a, b, D=mp.mpf('1.5')):
    return (moment(2*a+2*b)*A**(2*a+2*b)*(1-A)**(-2*b)
            +moment(2*D-2*b)*A**(2*D-2*b)*(1-A)**(2*a+2*b-2*D)
            +moment(2*D-2*a)*A**(2*D-2*a)*(1-A)**(-2*b))


def absolute_kernel_bound(a, b, D=mp.mpf('1.5')):
    W = mp.gamma(2*D)/mp.gamma(D+1)**2
    C0 = 2*D*D*mp.gamma(2*D-1)/mp.gamma(D)**4
    gap = min(2*(a+b), 2-2*(a+b))
    weighted = mp.sqrt(gamma_moment(a)*gamma_moment(a, 2)*gamma_moment(b)*gamma_moment(b, 2))
    return mp.gamma(D-a-b)**2*(8*D*D*W/(mp.gamma(D)**2*gap)*weighted
                               +C0*gamma_moment(a)*gamma_moment(b))


def mesh_bound(A, step, contour, shift):
    c, r = contour, shift
    if not 0 < c-r < c+r < mp.mpf('0.5'):
        raise ValueError('Shifted contours must lie strictly between 0 and 1/2')
    q = mp.exp(-2*mp.pi*r/step)
    rho = q/(1-q)
    axes = ((c-r, c), (c+r, c), (c, c-r), (c, c+r))
    corners = [(a, b) for a in (c-r, c+r) for b in (c-r, c+r)]
    term = lambda a, b: absolute_kernel_bound(a, b)*spatial_bound(A, a, b)
    return rho*mp.fsum(term(*p) for p in axes)+rho*rho*mp.fsum(term(*p) for p in corners)


def lattice_tail_constant(step, length, c, D=mp.mpf('1.5')):
    lam = 2*mp.atan(2*length/(2*c+1))
    t0 = 2*mp.exp(-lam*length)*mp.gamma(2*c)/(2*mp.cos(lam/2))**(2*c)
    t2 = 2*mp.exp(-lam*length)*mp.gamma(2*c+2)/(2*mp.cos(lam/2))**(2*c+2)
    t1 = mp.sqrt(t0*t2)
    d0 = gamma_moment(c)+step*mp.gamma(c)**2/(2*mp.pi)
    d2 = gamma_moment(c, 2)+step*mp.gamma(c+1)**2/(2*mp.pi)
    d1 = mp.sqrt(d0*d2)
    W = mp.gamma(2*D)/mp.gamma(D+1)**2
    C0 = 2*D*D*mp.gamma(2*D-1)/mp.gamma(D)**4
    P = 8*D*D*W/(mp.gamma(D)**2*min(4*c, 2-4*c))
    return mp.gamma(D-2*c)**2*(2*P*t1*d1+2*C0*t0*d0)


def bounds(angle, count=512, step=0.04, cutoff=10., contour=0.25, dps=60):
    if (not all(math.isfinite(x) for x in (angle, step, cutoff, contour))
            or not 0 < angle < math.pi/2 or step <= 0 or cutoff <= 0
            or not 0 < contour < 0.5 or not isinstance(count, int) or count < 2
            or not isinstance(dps, int) or dps < 30):
        raise ValueError('Invalid bound parameters')
    # Match the existing float-grid construction, including its ceil convention.
    n = math.ceil(cutoff/step)
    with mp.workdps(dps):
        a, h, c = map(mp.mpf, (angle, step, contour))
        A = mp.sin(a)**2
        length = n*h
        candidates = [min(c, mp.mpf('0.5')-c)*mp.mpf(r)
                      for r in ('0.6', '0.72', '0.8', '0.88', '0.92', '0.96')]
        mesh, shift = min((mesh_bound(A, h, c, r), r) for r in candidates)
        tail = lattice_tail_constant(h, length, c)*spatial_bound(A, c, c)
        pole_constant = (mp.gamma(mp.mpf('1.5')-2*c)**2*18/mp.gamma(mp.mpf('1.5'))**2
                         *gamma_moment(c)*gamma_moment(c, 2)/(16*(count-1)**4))
        pole = pole_constant*spatial_bound(A, c, c)
        return dict(half_angle=angle, count=count, step=step, cutoff=cutoff,
                    contour=contour, retained_frequency_index=n, actual_cutoff=float(length),
                    selected_shift=float(shift), pole_bound=float(pole),
                    mesh_bound=float(mesh), frequency_tail_bound=float(tail),
                    covered_error_bound=float(pole+mesh+tail))


def build():
    prior = json.loads(PRIOR.read_text())
    rows = []
    for old in prior['entropy_rows']:
        row = bounds(old['half_angle'])
        refined = bounds(old['half_angle'], dps=90)
        for key in ('pole_bound', 'mesh_bound', 'frequency_tail_bound', 'covered_error_bound'):
            if not math.isclose(row[key], refined[key], rel_tol=1e-13, abs_tol=1e-100):
                raise AssertionError('Precision refinement changed error bound')
        if not math.isclose(row['pole_bound'], entropy_pole_tail_bound(old['half_angle'], 512), rel_tol=1e-12):
            raise AssertionError('Independent pole bound mismatch')
        row['prior_Q1_estimate'] = old['Q1']
        row['covered_bound_relative_to_estimate'] = row['covered_error_bound']/abs(old['Q1'])
        rows.append(row)
    return dict(rows=rows, prior_report_sha256=sha(PRIOR), reviewed_proof_sha256=sha(REVIEW),
                scope='Analytic poles, frequency mesh and frequency cutoff bounds in exact arithmetic',
                bound_evaluation='mpmath 60/90 digits; converted to floats, not outward-rounded intervals',
                entropy_x_quadrature_bounded=False, floating_roundoff_bounded=False,
                explicit_pole_evaluation_error_bounded=False, total_numeric_error_certified=False,
                physical_higher_G_remainder_bounded=False, novelty_established=False)


def verify_report(old, new):
    from holographic_static_frequency import verify
    verify(old, new)
    for a, b in zip(old['rows'], new['rows']):
        for key in a:
            if not math.isclose(a[key], b[key], rel_tol=2e-12, abs_tol=0):
                raise AssertionError('High-precision bound differs: '+key)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Mellin error budget replay NUMERICAL (not interval verification)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    for row in result['rows']:
        print(row['half_angle'], row['covered_error_bound'], row['covered_bound_relative_to_estimate'])
    print('Final entropy quadrature and roundoff NOT bounded')


if __name__ == '__main__':
    main()
