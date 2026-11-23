#!/usr/bin/env python3
"""Source transport contribution to Fisher information, not a full bulk sum."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
import json

import numpy as np
from scipy.special import eval_jacobi, gammaln

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_surface import quadrature
from holographic_bulk_primary_source import BALL, mode_field, validate
from holographic_bulk_fock_constraints import moment

OUT = ROOT/'data/derived/holographic-bulk-source-transport-v1/report.json'


@lru_cache(maxsize=1024)
def log_moment(energy, ell, order=96):
    if not np.isfinite(energy) or energy <= 0 or isinstance(ell, bool) or int(ell) != ell:
        raise ValueError('Require positive energy and integer angular spin')
    ell = abs(int(ell))
    if ell:
        return (-1.)**ell*moment(energy+ell, order)/ell
    s, weights = quadrature(order, (0, 2))
    return float(np.dot(weights, (np.log(2)-s-.5)*np.exp(-s-1/s-1/(2-s)-energy*(s+.5))))


def direct_moment(energy, ell, ns=96, nphi=192):
    s, sw = quadrature(ns, (0, 2))
    phi, pw = quadrature(nphi, (0, 2*np.pi))
    tau = s[:, None]+.5
    logomega = np.log(2)-tau-np.log1p(2*np.exp(-tau)*np.cos(phi)+np.exp(-2*tau))
    weight = sw*np.exp(-s-1/s-1/(2-s)-energy*(s+.5))
    return float(np.sum(weight[:, None]*pw/(2*np.pi)*logomega*np.cos(ell*phi)))


def angular_modes(r, last=24, maxell=24, source_order=96):
    for value in (last, maxell):
        if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 48:
            raise ValueError('Require integer cutoffs0to48')
    r = np.asarray(r, dtype=float)
    if np.any(~np.isfinite(r)) or np.any(r <= 0):
        raise ValueError('Require positive finite radii')
    a = 1+r*r
    x = (1-r*r)/a
    fields, radials = [], []
    for ell in range(maxell+1):
        field, radial = np.zeros_like(r), np.zeros_like(r)
        for n in range(last+1):
            p, q = n+ell, n
            c = np.exp((gammaln(3+p)+gammaln(3+q)-2*gammaln(3)
                        -gammaln(p+1)-gammaln(q+1))/2)
            norm = (-1.)**n*np.exp((gammaln(n+1)+gammaln(n+ell+3)
                        -gammaln(n+ell+1)-gammaln(n+3))/2)/np.sqrt(2*np.pi)
            pref = norm*(r/np.sqrt(a))**ell*a**(-1.5)
            poly = eval_jacobi(n, ell, 2, x)
            dp = 0. if n == 0 else (n+ell+3)/2*eval_jacobi(n-1, ell+1, 3, x)
            amplitude = -2*(1 if ell == 0 else 2)*c*log_moment(3+2*n+ell, ell, source_order)
            field += amplitude*pref*poly
            radial += amplitude*pref*((ell/r-(ell+3)*r/a)*poly-4*r/a**2*dp)
        fields.append(field)
        radials.append(radial)
    return np.array(fields), np.array(radials)


def direct_field(dimension, r, angle, ns=64, nphi=128, logarithm=False, plane_fixed=False):
    validate(dimension)
    r, angle = np.broadcast_arrays(np.asarray(r, dtype=float), np.asarray(angle, dtype=float))
    if np.any(~np.isfinite(r+angle)) or np.any(r <= 0):
        raise ValueError('Require positive finite radii and finite angles')
    if logarithm and plane_fixed:
        raise ValueError('Logarithmic tangent and finite transport are distinct modes')
    s, sw = quadrature(ns, (0, 2))
    phi, pw = quadrature(nphi, (0, 2*np.pi))
    tau = s[:, None]+.5
    logomega = np.log(2)-tau-np.log1p(2*np.exp(-tau)*np.cos(phi)+np.exp(-2*tau))
    source = sw[:, None]*pw/(2*np.pi)*np.exp(-s-1/s-1/(2-s))[:, None]
    if logarithm:
        source = source*logomega
    if plane_fixed:
        source = source*np.exp((3-dimension)*logomega)
    rr, aa = r[..., None, None], angle[..., None, None]
    a = np.sqrt(1+rr*rr)
    delta = aa-phi
    den = 2*(a*np.cosh(tau)-rr*np.cos(delta))
    dr = 2*(rr/a*np.cosh(tau)-np.cos(delta))
    dphi = 2*rr*np.sin(delta)
    base = source*den**(-dimension)
    norm = np.sqrt(2/np.pi)
    total = lambda x: np.sum(x, axis=(-2, -1))
    return (-norm*total(base), norm*dimension*total(base*dr/den),
            norm*dimension*total(base*dphi/den))


def mode_bilinear(config):
    order, last, maxell, source_order = config
    alpha = 2*np.arctan(BALL)
    y, weights = quadrature(order, (0, 1))
    upper = np.sin(alpha)**2
    x = upper*(1-y*y)
    r = np.sqrt((1-x)/x)
    phi0, radial0 = mode_field(3., r, 32, source_order)
    fields, radials = angular_modes(r, last, maxell, source_order)
    opening = np.arctan2(np.sqrt(upper-x), np.cos(alpha))
    angular = []
    integral = lambda n: opening if n == 0 else np.sin(n*opening)/n
    for ell in range(maxell+1):
        angular.append(np.sqrt(1-x)*(integral(ell-1)+integral(ell+1))
                       -2*np.cos(alpha)*integral(ell))
    density = radials*radial0/x+3*fields*phi0
    measure = np.pi/(2*np.sin(alpha))*weights*2*upper*y/x**2
    terms = np.sum(density*np.array(angular)*measure, axis=1)
    return dict(configuration=list(config), bilinear=float(terms.sum()), angular_terms=terms.tolist())


def plane_integral(config):
    dimension, nr, ntheta, ns, nphi, kind = config
    if kind not in ('bilinear', 'plane_fixed'):
        raise ValueError('Unknown plane integral mode')
    rho, rw = quadrature(nr, (0, BALL))
    theta, tw = quadrature(ntheta, (0, np.pi))
    answer = 0.
    for rr, weight in zip(rho, rw):
        z, xx = rr*np.sin(theta), rr*np.cos(theta)
        r = np.sqrt((1-rr*rr)**2+4*xx*xx)/(2*z)
        angle = np.arctan2(2*xx, 1-rr*rr)
        field, radial, angular = direct_field(dimension, r, angle, ns, nphi,
            logarithm=kind == 'bilinear', plane_fixed=kind == 'plane_fixed')
        if kind == 'bilinear':
            base, base_radial = mode_field(3., r)
            density = (1+r*r)*base_radial*radial+3*base*field
        else:
            density = (1+r*r)*radial**2+angular**2/(r*r)+dimension*(dimension-2)*field**2
        tt = density/(2*z*z)
        answer += weight*np.pi/BALL*(BALL*BALL-rr*rr)*np.dot(tw, tt/np.sin(theta))
    return dict(configuration=list(config), value=float(answer))


def make_report(workers=8):
    if not 1 <= workers <= 12:
        raise ValueError('Require1to12workers')
    configs = [(96, 24, 24, 96), (128, 24, 24, 96), (192, 24, 24, 96),
        (192, 16, 24, 96), (192, 24, 16, 96), (192, 32, 32, 96), (192, 24, 24, 64)]
    planes = [(3., 32, 48, 64, 128, 'bilinear'), (3., 48, 64, 64, 128, 'bilinear'),
        (3., 48, 64, 96, 192, 'bilinear')]
    planes += [(3.+sign*step, 48, 64, 64, 128, 'plane_fixed')
               for step in (1e-3, 5e-4) for sign in (-1, 1)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(mode_bilinear, configs))
        direct = list(pool.map(plane_integral, planes))
    reference = rows[5]['bilinear']
    relative = lambda value: abs(value/reference-1)
    moments = [dict(energy=e, ell=l, analytic=log_moment(e, l), direct=direct_moment(e, l))
               for e in (3., 5., 9.) for l in (0, 1, 2, 3, 6)]
    for row in moments:
        row['relative_error'] = abs(row['analytic']/row['direct']-1)
    r, angle = np.array([.5, 1., 2., 10.]), np.array([.1, .3, .6, 1.])
    fields, radials = angular_modes(r, 32, 32)
    ell = np.arange(33)[:, None]
    sums = (np.sum(fields*np.cos(ell*angle), axis=0), np.sum(radials*np.cos(ell*angle), axis=0),
            np.sum(-ell*fields*np.sin(ell*angle), axis=0))
    kernel = direct_field(3., r, angle, 96, 192, logarithm=True)
    field_errors = [float(np.linalg.norm(a-b)/np.linalg.norm(b)) for a, b in zip(sums, kernel)]
    previous_path = ROOT/'data/derived/holographic-bulk-primary-source-v1/report.json'
    previous = json.loads(previous_path.read_text())
    q0, qd = (previous['wedges'][5][key] for key in ('coefficient', 'dimension_derivative'))
    expected = qd-2*reference
    finite = []
    for index, step in ((3, 1e-3), (5, 5e-4)):
        value = (direct[index+1]['value']-direct[index]['value'])/(2*step)
        finite.append(dict(step=step, derivative=value, relative_error=abs(value/expected-1)))
    ope_path = ROOT/'data/derived/holographic-scalar-finite-v1/report.json'
    ope = json.loads(ope_path.read_text())
    a1 = [float(Fraction(ope['refined_certificate']['a1'][key])) for key in ('lower', 'upper')]
    binding_path = ROOT/'data/derived/holographic-radial-binding-v1/report.json'
    binding = json.loads(binding_path.read_text())
    shift = float(Fraction(binding['special_case']['radial_binding_G']))
    targets = dict(Q0=q0, dimension_shift=shift, dimension_derivative_fixed_cylinder=qd,
        source_bilinear=reference, transport_correction=-2*shift*reference,
        Q1_primary_fixed_cylinder=shift*qd, Q1_primary_fixed_plane=shift*expected,
        a1_interval=a1,
        Q1_OPE_fixed_plane_input_interval=[shift*expected+c*q0/2 for c in a1],
        Q1_OPE_fixed_cylinder_input_interval=[shift*qd+c*q0/2 for c in a1])
    refinements = dict(radial=relative(rows[1]['bilinear']), radial_modes=relative(rows[3]['bilinear']),
        angular_modes=relative(rows[4]['bilinear']), source=relative(rows[6]['bilinear']),
        direct_grid=relative(direct[0]['value']), direct_source=abs(direct[1]['value']/direct[2]['value']-1))
    gates = dict(moment_transform=max(row['relative_error'] for row in moments) < 1e-8,
        field_transform=max(field_errors) < 1e-7,
        independent_bilinear=relative(direct[2]['value']) < 1e-6,
        refinements=max(refinements.values()) < 1e-6,
        finite_source_transport=finite[-1]['relative_error'] < 1e-5
            and finite[-1]['relative_error'] < finite[0]['relative_error'],
        nonzero_angular_required=abs(rows[5]['angular_terms'][0]/reference-1) > 1e-3,
        upstream=bool(previous['all_gates_pass'] and ope['coefficient_is_derived_not_fitted']))
    paths = [previous_path, ope_path, binding_path, ROOT/'scripts/holographic_bulk_source_transport.py',
        ROOT/'tests/test_holographic_bulk_source_transport.py',
        ROOT/'docs/holographic_bulk_source_transport_protocol_20261004.md',
        ROOT/'scripts/holographic_bulk_primary_source.py', ROOT/'scripts/holographic_bulk_fock_constraints.py',
        ROOT/'scripts/holographic_bulk_surface.py', ROOT/'scripts/holographic_report_replay.py']
    return dict(schema='holographic-bulk-source-transport-v1', moments=moments, field_errors=field_errors,
        mode_integrals=rows, direct_integrals=direct, finite_dimension_checks=finite,
        refinements=refinements, conditional_targets=targets,
        omitted_angular_relative_error=abs(rows[5]['angular_terms'][0]/reference-1),
        gates=gates, all_gates_pass=all(gates.values()), provenance={str(p.relative_to(ROOT)): sha(p) for p in paths},
        scope=dict(source_induced_tangent_piece=True, complete_interacting_tangent=False,
            full_missing_matter_diagrams=False, physical_selected_diagram=False, paper_finite_scheme_matched=False,
            target_interval_includes_numerical_errors=False, nonuniform_entropy_computed=False,
            affine_state_map=False, full_bulk_reconstruction=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=8)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full source transport replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()
