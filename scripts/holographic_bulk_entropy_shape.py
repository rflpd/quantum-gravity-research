#!/usr/bin/env python3
"""Leading actual-state entropy shape tests from canonical scalar pairs."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_fock_constraints as fock
import holographic_bulk_metric as prepared
import holographic_bulk_surface as surface

OUT = ROOT/'data/derived/holographic-bulk-entropy-shape-v1/report.json'
KAPPA = -3/np.sqrt(2)


def horizon_coordinates(v, y, side=1, radius=prepared.BALL):
    v, y = np.broadcast_arrays(np.asarray(v, dtype=float), np.asarray(y, dtype=float))
    if side not in (-1, 1) or not 0 < radius < 1 or np.any(v < 0) or not np.all(np.isfinite(v+y)):
        raise ValueError('Require finite nonnegative horizon parameter, side +/-1 and0<a<1')
    a = radius
    c, s = np.cosh(y), np.sinh(y)
    alpha, beta = (1+a*a)/(2*a), (1-a*a)/(2*a)
    u, w, z = alpha*c+beta*v/2, side*v/2, beta*c+alpha*v/2
    r = np.hypot(s, z)
    time = np.arctan2(w, u)
    dt = side*alpha*c/(2*(u*u+w*w))
    dr, dphi = alpha*z/(2*r), -alpha*s/(2*r*r)
    null = -(1+r*r)*dt*dt+dr*dr/(1+r*r)+r*r*dphi*dphi
    return time, r, dt, dr, dphi, null


def null_pair_stress(v, y, last=32, source_order=96, side=1, radial_only=False):
    fock.cutoff_check(last)
    time, r, dt, dr, dphi, _ = horizon_coordinates(v, y, side)
    p, q, c = fock.mode_grid(last)
    modes, derivative = fock.radial_modes(p, q, r[..., None, None])
    answer = np.zeros_like(r)
    for k in range(last+1):
        u, ur = modes[..., :k+1, :k+1], derivative[..., :k+1, :k+1]
        vv, vr = u[..., ::-1, ::-1], ur[..., ::-1, ::-1]
        pp, qq = p[:k+1, :k+1], q[:k+1, :k+1]
        cc = c[:k+1, :k+1]
        ell, energy = pp-qq, 3+2*k
        omega, other = fock.DELTA+pp+qq, fock.DELTA+2*k-pp-qq
        pair = -np.sqrt(2)*cc*cc[::-1, ::-1]*fock.moment(energy, source_order)
        if radial_only:
            pair = pair*(ell == 0)
        du = ur*dr[..., None, None] + 1j*u*(ell*dphi[..., None, None]-omega*dt[..., None, None])
        dv = vr*dr[..., None, None] + 1j*vv*(-ell*dphi[..., None, None]-other*dt[..., None, None])
        phase = np.exp(-1j*energy*time)[..., None, None]
        answer += 2*np.real(np.sum(pair*du*dv*phase, axis=(-2, -1)))
    return answer


def kernel_stress(v, y, ns=64, nphi=128):
    b, eta, weight = prepared.source_grid(ns, nphi)
    aa, c = prepared.horizon_coefficients(y, prepared.BALL, b, eta)
    vv = np.asarray(v)[..., None]
    fvv = 24*prepared.BALL**3*np.sum(weight*(c*c/(aa+c*vv)**5).real, axis=-1)
    return KAPPA*fvv/(16*np.pi)


def endpoint_shape(y, ns=64, nphi=128):
    aa, _, c, weight = surface.source_data(y, ns, nphi)
    fp = -6*prepared.BALL**3*np.sum(weight*c.real/aa**4, axis=-1)
    return KAPPA*fp/8


def flux_shape(y, order=192, last=32, source_order=96, side=1):
    u, weight = surface.quadrature(order, (0, 1))
    scale = 2*np.cosh(y)
    v = scale*u/(1-u)
    return float(-2*np.pi*np.dot(weight*scale/(1-u)**2,
        null_pair_stress(v, y, last, source_order, side)))


def local_case(y):
    v = np.array([0., .5, 2., 10.])
    target = kernel_stress(v, y)
    denominator = max(1e-12, float(np.linalg.norm(target)))
    shells = [null_pair_stress(v, y, n) for n in (16, 24, 32)]
    fine = shells[-1]
    source = null_pair_stress(v, y, 32, 64)
    partial = null_pair_stress(v, y, radial_only=True)
    past = null_pair_stress(v, y, side=-1)
    flux = [flux_shape(y, n) for n in (64, 128, 192)]
    endpoint = float(endpoint_shape(y))
    shell_flux = flux_shape(y, 192, 24)
    source_flux = flux_shape(y, 192, 32, 64)
    return dict(y=y, v=v.tolist(), stress=fine.tolist(), kernel_stress=target.tolist(),
        local_relative_error=float(np.linalg.norm(fine-target)/denominator),
        shells=[dict(last=n, relative_error=float(np.linalg.norm(value-target)/denominator))
                for n, value in zip((16, 24, 32), shells)],
        shell_relative_change=float(np.linalg.norm(shells[-2]-fine)/denominator),
        source_relative_change=float(np.linalg.norm(source-fine)/denominator),
        horizon_reflection_error=float(np.linalg.norm(past-fine)/denominator),
        null_tangent_absolute_error=float(np.max(np.abs(horizon_coordinates(v, y)[-1]))),
        missing_bra_relative_error=float(np.linalg.norm(fine/2-target)/denominator),
        missing_angular_pairs_relative_error=float(np.linalg.norm(partial-target)/denominator),
        horizon_fluxes=[dict(order=n, shape=value) for n, value in zip((64, 128, 192), flux)],
        endpoint_shape=endpoint, shape_relative_error=abs(flux[-1]/endpoint-1),
        flux_quadrature_relative_change=abs(flux[-2]/flux[-1]-1),
        flux_shell_relative_change=abs(shell_flux/flux[-1]-1),
        flux_source_relative_change=abs(source_flux/flux[-1]-1))


def spatial_modular(radius, nr, ntheta, last=32, source_order=96):
    rho, rw = surface.quadrature(nr, (0, radius))
    theta, tw = surface.quadrature(ntheta, (0, np.pi))
    energy, derivative = 0., 0.
    for r, weight in zip(rho, rw):
        z, x = r*np.sin(theta), r*np.cos(theta)
        global_r = np.sqrt((1-r*r)**2+4*x*x)/(2*z)
        stress = fock.pair_response(0., global_r, last, source_order)[0][:, 1, 1]
        tt = 4*stress/(1+r*r)**2
        density = np.dot(tw, tt/np.sin(theta))
        energy += weight*np.pi*(radius*radius-r*r)/radius*density
        derivative += weight*np.pi*(1+r*r/(radius*radius))*density
    return dict(radius=radius, quadrature=[nr, ntheta], last=last, source_order=source_order,
                modular_energy=float(energy), radius_derivative=float(derivative))


def transverse_node(job):
    y, flux_order, last = job
    shape = flux_shape(y, flux_order, last)
    return shape


def transverse_case(pool, order, limit, flux_order, last):
    y, weights = surface.quadrature(order, (-limit, limit))
    shapes = np.array(list(pool.map(transverse_node, [(yy, flux_order, last) for yy in y])))
    # Both normal directions have the same flux for this reflected preparation.
    derivative = -2/prepared.BALL*np.dot(weights, np.cosh(y)*shapes)
    fp = 8*endpoint_shape(y)/KAPPA
    v_upper_over_G = -KAPPA*fp
    second_charge = np.dot(weights, 2*v_upper_over_G*shapes)
    expected_second = np.dot(weights, -9*fp*fp/8)
    return dict(order=order, limit=limit, flux_order=flux_order, last=last,
        radius_derivative=float(derivative), second_charge_over_G=float(second_charge),
        target_second_charge_over_G=float(expected_second),
        charge_relative_error=float(abs(second_charge/expected_second-1)))


def spatial_job(config):
    return spatial_modular(*config)


def make_report(workers=12):
    if not 1 <= workers <= 28:
        raise ValueError('Require between1and28 independent workers')
    a = prepared.BALL
    configs = [(a, 32, 48, 32, 96), (a, 48, 64, 32, 96), (a, 64, 96, 32, 96),
               (a, 64, 96, 24, 96), (a, 64, 96, 32, 64)]
    configs += [(a+sign*step, 64, 96, 32, 96) for step in (1e-3, 5e-4) for sign in (-1, 1)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        points = list(pool.map(local_case, (0., .4, .9, 2.)))
        spatial = list(pool.map(spatial_job, configs))
        transverse = [transverse_case(pool, *config) for config in
                      ((64, 6, 128, 24), (96, 8, 192, 32), (128, 10, 192, 32))]
    target = spatial[2]['radius_derivative']
    comparisons = dict(
        spatial_relative_change=abs(spatial[1]['radius_derivative']/target-1),
        spatial_shell_relative_change=abs(spatial[3]['radius_derivative']/target-1),
        spatial_source_relative_change=abs(spatial[4]['radius_derivative']/target-1),
        transverse_relative_change=abs(transverse[-2]['radius_derivative']/transverse[-1]['radius_derivative']-1),
        independent_entropy_relative_error=abs(transverse[-1]['radius_derivative']/target-1))
    finite = [dict(step=step, derivative=(spatial[j+1]['modular_energy']-spatial[j]['modular_energy'])/(2*step))
              for j, step in ((5, 1e-3), (7, 5e-4))]
    for row in finite:
        row['relative_error'] = abs(row['derivative']/target-1)
    gates = dict(canonical_null_stress=all(p['local_relative_error'] < 1e-7 for p in points),
        local_shells=all(p['shell_relative_change'] < 1e-7 for p in points),
        source_moments=all(p['source_relative_change'] < 1e-7 for p in points),
        both_horizons=all(p['horizon_reflection_error'] < 1e-12 for p in points),
        null_map=all(p['null_tangent_absolute_error'] < 1e-12 for p in points),
        half_flux_shape=all(p['shape_relative_error'] < 1e-6 for p in points),
        flux_refinements=all(max(p[k] for k in ('flux_quadrature_relative_change',
            'flux_shell_relative_change', 'flux_source_relative_change')) < 1e-6 for p in points),
        negative_controls=all(p['missing_bra_relative_error'] > .49 for p in points)
            and max(p['missing_angular_pairs_relative_error'] for p in points) > .001,
        entropy_refinements=max(comparisons[k] for k in comparisons if k != 'independent_entropy_relative_error') < 1e-6,
        independent_entropy_derivative=comparisons['independent_entropy_relative_error'] < 1e-5,
        finite_difference=finite[-1]['relative_error'] < 1e-4
            and finite[-1]['relative_error'] < finite[0]['relative_error'],
        second_charge_shape=transverse[-1]['charge_relative_error'] < 1e-6)
    paths = ['docs/holographic_bulk_entropy_shape_protocol_20261004.md',
        'scripts/holographic_bulk_entropy_shape.py', 'tests/test_holographic_bulk_entropy_shape.py',
        'scripts/holographic_bulk_fock_constraints.py', 'scripts/holographic_bulk_metric.py',
        'scripts/holographic_bulk_surface.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-fock-constraints-v1/report.json',
        'data/derived/holographic-bulk-gauge-source-v1/report.json']
    return dict(schema='holographic-bulk-entropy-shape-v1', points=points, spatial=spatial,
        transverse=transverse, comparisons=comparisons, finite_difference=finite,
        gates=gates, all_gates_pass=all(gates.values()), provenance={p: sha(ROOT/p) for p in paths},
        conventions=dict(state='fixed compact normalized free pair tangent',
            order='linear preparation and leading G^0 matter; V times shape is O(G)',
            horizon_shape='-2pi integral_0^infinity T_vv on both p and m horizons',
            radius_profile='delta p=delta m=-coshY delta a/a'),
        scope=dict(canonical_matter_flux=True, independent_radius_entropy_derivative=True,
            arbitrary_shape_theorem_proved_by_numerics=False, full_matter_surface_form=False,
            interacting_state=False, physical_selected_diagram=False, full_order_G_entropy=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=12)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full entropy-shape report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(serialized)
        print(OUT)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Entropy-shape gate failed; report preserved')


if __name__ == '__main__':
    main()
