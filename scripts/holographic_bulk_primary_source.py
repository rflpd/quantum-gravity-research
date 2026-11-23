#!/usr/bin/env python3
"""Conditional primary-source Fisher diagnostic via an auxiliary scalar."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from scipy.special import eval_jacobi, gammaln

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_surface import quadrature
from holographic_bulk_fock_constraints import moment

OUT = ROOT/'data/derived/holographic-bulk-primary-source-v1/report.json'
BALL = float(np.tan(np.pi/8))


def validate(dimension, radius=None):
    if not np.isfinite(dimension) or dimension <= 2:
        raise ValueError('Require finite dimension greater than2 for this diagnostic')
    if radius is not None and (not np.isfinite(radius) or not 0 < radius < 1):
        raise ValueError('Require finite ball radius between0and1')


def kernel_field(dimension, r, ns=64, nphi=128):
    validate(dimension)
    r = np.asarray(r, dtype=float)
    if np.any(~np.isfinite(r)) or np.any(r < 0):
        raise ValueError('Require finite nonnegative radial coordinates')
    s, sw = quadrature(ns, (0, 2))
    phi, pw = quadrature(nphi, (0, 2*np.pi))
    weight = sw[:, None]*pw[None, :]/(2*np.pi)*np.exp(-s-1/s-1/(2-s))[:, None]
    rr = r[..., None, None]
    a = np.sqrt(1+rr*rr)
    den = 2*(a*np.cosh(s[:, None]+.5)-rr*np.cos(phi))
    dr = 2*(rr/a*np.cosh(s[:, None]+.5)-np.cos(phi))
    base = weight*den**(-dimension)
    logden = np.log(den)
    norm = np.sqrt(2/np.pi)
    total = lambda x: np.sum(x, axis=(-2, -1))
    field = -norm*total(base)
    radial = norm*dimension*total(base*dr/den)
    dd = norm*total(base*logden)
    radial_dd = norm*total(base*dr/den*(1-dimension*logden))
    return field, radial, dd, radial_dd


def mode_field(dimension, r, last=32, source_order=96):
    validate(dimension)
    if isinstance(last, bool) or not isinstance(last, int) or not 0 <= last <= 64:
        raise ValueError('Require integer shell cutoff0to64')
    r = np.asarray(r, dtype=float)
    if np.any(~np.isfinite(r)) or np.any(r < 0):
        raise ValueError('Require finite nonnegative radial coordinates')
    a = 1+r*r
    x = (1-r*r)/a
    field, radial = np.zeros_like(r), np.zeros_like(r)
    for k in range(last+1):
        c = np.exp(gammaln(dimension+k)-gammaln(dimension)-gammaln(k+1))
        amplitude = -2*c*moment(dimension+2*k, source_order)
        pref = (-1.)**k*a**(-dimension/2)/np.sqrt(2*np.pi)
        poly = eval_jacobi(k, 0, dimension-1, x)
        dp = 0. if k == 0 else (k+dimension)/2*eval_jacobi(k-1, 1, dimension, x)
        field += amplitude*pref*poly
        radial += amplitude*pref*(-dimension*r/a*poly-4*r/a**2*dp)
    return field, radial


def global_wedge(config):
    dimension, radius, order, ns, nphi = config
    validate(dimension, radius)
    alpha = 2*np.arctan(radius)
    # x=1/(1+r^2); y removes the square-root endpoint at the wedge tip.
    y, weights = quadrature(order, (0, 1))
    upper = np.sin(alpha)**2
    x = upper*(1-y*y)
    r = np.sqrt((1-x)/x)
    field, radial, dd, radial_dd = kernel_field(dimension, r, ns, nphi)
    opening = np.arctan2(np.sqrt(upper-x), np.cos(alpha))
    angular = np.sqrt(upper-x)-np.cos(alpha)*opening
    m2 = dimension*(dimension-2)
    density = radial**2/x+m2*field**2
    derivative = 2*radial*radial_dd/x+(2*dimension-2)*field**2+2*m2*field*dd
    measure = np.pi/np.sin(alpha)*weights*2*upper*y*angular/x**2
    return dict(configuration=list(config), coefficient=float(np.dot(measure, density)),
                dimension_derivative=float(np.dot(measure, derivative)))


def plane_wedge(radius, order=96, last=32):
    validate(3., radius)
    rho, rw = quadrature(order, (0, radius))
    theta, tw = quadrature(order, (0, np.pi))
    r = rho[:, None]
    z, xx = r*np.sin(theta), r*np.cos(theta)
    global_r = np.sqrt((1-r*r)**2+4*xx*xx)/(2*z)
    field, radial = mode_field(3., global_r, last)
    tt = ((1+global_r**2)*radial**2+3*field**2)/(2*z*z)
    measure = rw[:, None]*tw[None, :]*np.pi/radius*(radius**2-r*r)/np.sin(theta)
    return float(np.sum(measure*tt))


def global_energy(order=192):
    x, weights = quadrature(order, (0, 1))
    r = np.sqrt((1-x)/x)
    field, radial = mode_field(3., r)
    integrated = float(np.pi/2*np.dot(weights/x**2, radial**2/x+3*field**2))
    spectral = float(sum((3+2*k)*(((k+1)*(k+2)/2)*moment(3+2*k))**2 for k in range(33)))
    return dict(integrated=integrated, spectral=spectral, relative_error=abs(integrated/spectral-1))


def field_controls():
    r = np.array([0., .5, 1., 2., 10.])
    rows = []
    for dimension in (2.9, 3., 3.1):
        direct = kernel_field(dimension, r)
        modes = mode_field(dimension, r)
        coarse = mode_field(dimension, r, 24)
        fine = kernel_field(dimension, r, 96, 192)
        errors = lambda a, b: [float(np.max(np.abs(aa-bb))/max(1e-15, np.max(np.abs(bb))))
                               for aa, bb in zip(a, b)]
        step = 1e-4
        plus, minus = kernel_field(dimension+step, r), kernel_field(dimension-step, r)
        derivative = [(plus[i]-minus[i])/(2*step) for i in (0, 1)]
        rows.append(dict(dimension=dimension, field=direct[0].tolist(), radial=direct[1].tolist(),
            representation_errors=errors(direct[:2], modes), shell_changes=errors(coarse, modes),
            source_changes=errors(direct, fine), derivative_errors=errors(derivative, direct[2:])))
    return rows


def make_report(workers=8):
    if not 1 <= workers <= 12:
        raise ValueError('Require1to12workers')
    configs = [(3., a, n, 64, 128) for a in (.2, BALL, .6) for n in (128, 192, 256)]
    configs += [(3., BALL, 256, 96, 192)]
    configs += [(3.+sign*step, BALL, 256, 64, 128) for step in (1e-3, 5e-4) for sign in (-1, 1)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(global_wedge, configs))
        planes = list(pool.map(plane_wedge, (.2, BALL, .6)))
    base = rows[5]
    differences = [dict(step=step, derivative=(rows[i+1]['coefficient']-rows[i]['coefficient'])/(2*step))
                   for i, step in ((10, 1e-3), (12, 5e-4))]
    for row in differences:
        row['relative_error'] = abs(row['derivative']/base['dimension_derivative']-1)
    refinements = {name: abs(rows[9][name]/base[name]-1) for name in ('coefficient', 'dimension_derivative')}
    spatial = [dict(radius=a, plane=value, global_value=rows[3*i+2]['coefficient'],
                    relative_error=abs(value/rows[3*i+2]['coefficient']-1))
               for i, (a, value) in enumerate(zip((.2, BALL, .6), planes))]
    radial = [{name: abs(rows[3*i+1][name]/rows[3*i+2][name]-1)
               for name in ('coefficient', 'dimension_derivative')} for i in range(3)]
    fields, energy = field_controls(), global_energy()
    gates = dict(field_representations=max(max(r['representation_errors']) for r in fields) < 1e-7,
        field_shells=max(max(r['shell_changes']) for r in fields) < 1e-7,
        source_refinement=max(list(refinements.values())+[max(r['source_changes']) for r in fields]) < 1e-6,
        differentiated_kernel=max(max(r['derivative_errors']) for r in fields) < 1e-6,
        independent_wedge=max(r['relative_error'] for r in spatial) < 1e-6,
        radial_refinement=max(max(r.values()) for r in radial) < 1e-6,
        dimension_difference=differences[-1]['relative_error'] < 1e-5
            and differences[-1]['relative_error'] < differences[0]['relative_error'],
        global_energy=energy['relative_error'] < 1e-7,
        positive_monotone=0 < rows[2]['coefficient'] < rows[5]['coefficient'] < rows[8]['coefficient'])
    paths = ['scripts/holographic_bulk_primary_source.py', 'tests/test_holographic_bulk_primary_source.py',
        'docs/holographic_bulk_primary_source_protocol_20261004.md',
        'scripts/holographic_bulk_fock_constraints.py', 'scripts/holographic_bulk_surface.py',
        'scripts/holographic_report_replay.py', 'docs/holographic_bulk_state_argument_20261001.md',
        'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-primary-source-v1', wedges=rows, plane_checks=spatial,
        field_checks=fields, energy=energy, dimension_differences=differences,
        refinements=dict(source=refinements, radial=radial),
        source_rescaling=dict(z=1., coefficient_shift=2*base['coefficient']),
        missing_bra_relative_error=.75, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        conventions=dict(source='fixed compact cylinder source; unit scalar primary',
            dimension=3., coefficient='D(relative)=lambda^2 Q+o(lambda^2), Hessian=2Q',
            auxiliary_mass_squared='D(D-2), not the physical scalar mass'),
        scope=dict(auxiliary_primary_diagnostic=True, physical_composite_lift_established=False,
            physical_selected_diagram=False, independent_matter_diagrams=False,
            full_bulk_reconstruction=False, affine_state_map=False, new_physics=False))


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
        print('Full primary-source diagnostic replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Diagnostic gates failed; report preserved')


if __name__ == '__main__':
    main()
