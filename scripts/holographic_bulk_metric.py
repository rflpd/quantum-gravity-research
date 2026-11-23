#!/usr/bin/env python3
"""Separated canonical metric leg and compact-source horizon controls only."""

import argparse
from functools import lru_cache
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_moving_fourpoint import verify_report
import holographic_model_sources as archive

PROTOCOL = ROOT/'docs/holographic_bulk_metric_protocol_20261004.md'
REVIEW = ROOT/'docs/holographic_bulk_metric_boundary_review_20261004.md'
OUT = ROOT/'data/derived/holographic-bulk-metric-v1/report.json'
BALL = float(np.tan(np.pi/8))
GRIDS = ((24, 48, 64), (40, 80, 96), (64, 128, 128))


def _zero(value):
    return sp.cancel(value) == 0


@lru_cache(maxsize=1)
def tensor_identities():
    z, x, y = q = sp.symbols('z x y', real=True, positive=True)
    g = sp.eye(3)/z**2
    gi = sp.eye(3)*z**2
    f = z**3/(z*z+x*x+y*y)**3
    df = [sp.diff(f, t) for t in q]
    n = [sp.cancel(t/(3*f)) for t in df]
    gamma = [[[(-int(a == b)*int(c == 0)-int(a == c)*int(b == 0)
                +int(b == c)*int(a == 0))/z for c in range(3)]
              for b in range(3)] for a in range(3)]
    hess = sp.Matrix(3, 3, lambda a, b: sp.cancel(
        sp.diff(df[b], q[a])-sum(gamma[c][a][b]*df[c] for c in range(3))))
    h = hess-f*g
    box = sp.cancel(sum(gi[a, a]*hess[a, a] for a in range(3)))
    n2 = sp.cancel(sum(gi[a, a]*n[a]**2 for a in range(3)))
    k2 = f/(2*sp.pi)
    stress = sp.Matrix(3, 3, lambda a, b:
                       sp.Rational(9, 2)*k2*n[a]*n[b]
                       -g[a, b]*(sp.Rational(9, 4)*n2-sp.Rational(3, 4))*k2)
    divergence = []
    for b in range(3):
        divergence.append(sp.cancel(sum(gi[a, a]*(sp.diff(h[a, b], q[a])
            -sum(gamma[c][a][a]*h[c, b]+gamma[c][a][b]*h[a, c]
                 for c in range(3))) for a in range(3))))

    # Independently vary Ricci for the conformal perturbation h_ab=f*g_ab.
    dc = [[[(int(c == b)*df[a]+int(c == a)*df[b]
             -g[a, b]*gi[c, c]*df[c])/2 for b in range(3)]
           for a in range(3)] for c in range(3)]

    def cov_dc(c, a, b, d):
        return sp.diff(dc[c][a][b], q[d])+sum(
            gamma[c][d][e]*dc[e][a][b]-gamma[e][d][a]*dc[c][e][b]
            -gamma[e][d][b]*dc[c][a][e] for e in range(3))

    dric = sp.Matrix(3, 3, lambda a, b: sp.cancel(sum(
        cov_dc(c, a, b, c)-cov_dc(c, a, c, b) for c in range(3))))
    dr = sp.cancel(sum(gi[a, a]*dric[a, a] for a in range(3))+6*f)
    econformal = dric-g*dr/2+2*f*g
    v = [gi[a, a]*df[a]/2 for a in range(3)]
    lie = sp.Matrix(3, 3, lambda a, b: sum(
        v[c]*sp.diff(g[a, b], q[c])+g[c, b]*sp.diff(v[c], q[a])
        +g[a, c]*sp.diff(v[c], q[b]) for c in range(3)))
    identities = dict(
        busemann_unit=_zero(n2-1),
        scalar_eigenvalue=_zero(box-3*f),
        hessian_form=all(_zero(h[a, b]-4*f*(3*n[a]*n[b]-g[a, b]))
                         for a in range(3) for b in range(3)),
        stress_normalization=all(_zero(stress[a, b]-3*h[a, b]/(16*sp.pi))
                                 for a in range(3) for b in range(3)),
        traceless=_zero(sum(gi[a, a]*h[a, a] for a in range(3))),
        transverse=all(_zero(d) for d in divergence),
        conformal_scalar_variation=_zero(dr),
        conformal_einstein=all(_zero(econformal[a, b]+h[a, b]/2)
                              for a in range(3) for b in range(3)),
        hessian_is_lie=all(_zero(lie[a, b]-hess[a, b])
                          for a in range(3) for b in range(3)),
        canonical_einstein_source=all(_zero(3*h[a, b]/2-8*sp.pi*stress[a, b])
                                      for a in range(3) for b in range(3)),
    )
    # E(L_v g)=L_v E(g)=0 is covariance, not permission to drop boundary data.
    identities['particular_einstein'] = (identities['hessian_is_lie']
                                         and identities['conformal_einstein'])
    wrong = sp.cancel(3*h[0, 0]-8*sp.pi*stress[0, 0])
    identities['double_vertex_rejected'] = not _zero(wrong)
    return identities


def horizon_geometry():
    p, m, yy = coords = sp.symbols('p m yy', real=True)
    r2 = 1+p*m
    g = sp.Matrix([[-m*m/(4*r2), (2+p*m)/(4*r2), 0],
                   [(2+p*m)/(4*r2), -p*p/(4*r2), 0], [0, 0, r2]])
    gi = g.inv()
    connection = [sp.cancel(sum(gi[a, b]*(2*sp.diff(g[b, 0], p)
                   -sp.diff(g[0, 0], coords[b]))/2 for b in range(3)))
                  for a in range(3)]
    return dict(horizon_null=_zero(g[0, 0].subs(m, 0)),
                affine_horizon=all(_zero(c.subs(m, 0)) for c in connection),
                bifurcation_g_plus_minus=str(g[0, 1].subs({p: 0, m: 0})))


def hw_jet_identities():
    p, m, yy = q = sp.symbols('p m yy', real=True)
    r2 = 1+p*m
    g = sp.Matrix([[-m*m/(4*r2), (2+p*m)/(4*r2), 0],
                   [(2+p*m)/(4*r2), -p*p/(4*r2), 0], [0, 0, r2]])
    gi = g.inv()
    f0, fp, fm, fpp, fpm, fmm = [sp.Function(n)(yy) for n in
                                 ('F0', 'Fp', 'Fm', 'Fpp', 'Fpm', 'Fmm')]
    f = f0+p*fp+m*fm+p*p*fpp/2+p*m*fpm+m*m*fmm/2
    df = sp.Matrix([sp.diff(f, a) for a in q])
    lower_v = df/2
    upper_v = gi*lower_v
    at_x = {p: 0, m: 0}
    # All background Christoffel symbols vanish at X in these coordinates.
    gamma_zero = all(_zero(sum(gi[a, d]*(sp.diff(g[d, c], q[b])
        +sp.diff(g[d, b], q[c])-sp.diff(g[b, c], q[d]))/2
        for d in range(3)).subs(at_x))
        for a in range(3) for b in range(3) for c in range(3))
    hx = sp.Matrix(3, 3, lambda a, b:
                   (-sp.diff(f, q[a], q[b])+g[a, b]*f).subs(at_x))
    lie = sp.Matrix(3, 3, lambda a, b: sum(
        upper_v[c]*sp.diff(g[a, b], q[c])+g[c, b]*sp.diff(upper_v[c], q[a])
        +g[a, c]*sp.diff(upper_v[c], q[b]) for c in range(3)).subs(at_x))
    xi = [2*sp.pi*p, -2*sp.pi*m, 0]
    conformal = f*g
    boost = sp.Matrix(3, 3, lambda a, b: sum(
        xi[c]*sp.diff(conformal[a, b], q[c])
        +conformal[c, b]*sp.diff(xi[c], q[a])
        +conformal[a, c]*sp.diff(xi[c], q[b]) for c in range(3)).subs(at_x))
    return dict(
        connection_zero_at_X=gamma_zero,
        conformal_representative=all(_zero(hx[a, b]+lie[a, b]-conformal[a, b].subs(at_x))
                                     for a in range(3) for b in range(3)),
        hw_boost_condition=all(_zero(component) for component in boost),
        hw_normal_derivatives=all(_zero((sp.diff(upper_v[1-a], q[a])).subs(at_x)+hx[a, a])
                                  for a in (0, 1)),
        hw_mixed_derivatives=all(_zero((sp.diff(lower_v[2], q[a])
            +sp.diff(lower_v[a], yy)).subs(at_x)+hx[a, 2]) for a in (0, 1)),
        lowered_endpoint_value=_zero(lower_v[0].subs(at_x)-fp/2),
    )


def order_check(order):
    if isinstance(order, bool) or not isinstance(order, int) or order < 2:
        raise ValueError('Quadrature order must be an integer >=2')


def radius_check(radius):
    if not np.isfinite(radius) or radius <= 0:
        raise ValueError('Ball radius must be finite and positive')


def source_grid(ns, nphi):
    order_check(ns)
    order_check(nphi)
    return _source_grid(ns, nphi)


@lru_cache(maxsize=8)
def _source_grid(ns, nphi):
    u, wu = np.polynomial.legendre.leggauss(ns)
    v, wv = np.polynomial.legendre.leggauss(nphi)
    s, phi = u+1, np.pi*(v+1)
    zc = np.exp(-s[:, None]-.5+1j*phi[None, :])
    w = 1j*(zc-1)/(zc+1)
    omega = 2*np.abs(zc)/np.abs(1+zc)**2
    j = np.exp(-s-1/s-1/(2-s))
    weight = omega**3*j[:, None]*wu[:, None]*wv[None, :]/2
    arrays = (w.real.ravel(), w.imag.ravel(), weight.ravel())
    for array in arrays:
        array.setflags(write=False)
    return arrays


def horizon_coefficients(y, radius, b, eta):
    radius_check(radius)
    if not np.isfinite(y):
        raise ValueError('Y must be finite')
    a = np.cosh(y)*(radius**2+b*b+eta*eta)-2*radius*np.sinh(y)*b
    c = (b*b+eta*eta-radius**2)/2-1j*radius*eta
    return a, c


def endpoint_shift(y, radius=BALL, ns=64, nphi=128):
    b, eta, weight = source_grid(ns, nphi)
    a, c = horizon_coefficients(y, radius, b, eta)
    derivative = 2*np.dot(weight, (-3*radius**3*c/a**4).real)
    return float(3/(2*np.sqrt(2))*derivative)


def integrated_shift(y, radius=BALL, ns=64, nphi=128, nv=128):
    order_check(nv)
    b, eta, weight = source_grid(ns, nphi)
    a, c = horizon_coefficients(y, radius, b, eta)
    q, w = np.polynomial.legendre.leggauss(nv)
    t = (q+1)/2
    v = t/(1-t)
    integral_weights = w/(2*(1-t)**2)
    d2 = 12*radius**3*c[:, None]**2/(a[:, None]+c[:, None]*v)**5
    integral = 2*np.dot(weight, d2.real @ integral_weights)
    return float(-3/(2*np.sqrt(2))*integral)


def coordinate_kernel_error(y, radius=BALL, ns=24, nphi=48):
    b, eta, _ = source_grid(ns, nphi)
    a, c = horizon_coefficients(y, radius, b, eta)
    errors = []
    for v in (0., .5, 2.):
        d = np.cosh(y)+v/2
        time, x, z = radius*v/(2*d), radius*np.sinh(y)/d, radius/d
        original = z**3/(z*z+(x-b)**2+(1j*time-eta)**2)**3
        horizon = radius**3/(a+c*v)**3
        errors.append(np.max(np.abs(original-horizon)/np.maximum(1e-300, np.abs(original))))
    return float(max(errors))


def global_source_control(y, radius=BALL, order=128):
    order_check(order)
    radius_check(radius)
    if not np.isfinite(y):
        raise ValueError('Y must be finite')
    q, weights = np.polynomial.legendre.leggauss(order)
    s = q+1
    j = np.exp(-s-1/s-1/(2-s))
    c = 2*radius/((1+radius**2)*np.cosh(y))
    dc = c*(radius**2-1)/(2*(1+radius**2)*np.cosh(y))
    ch = np.cosh(s+.5)
    numerator = 2*ch**2+1-c*c
    denominator = ch**2-1+c*c
    f = c**3*numerator/(8*denominator**2.5)
    derivative = ((3*c*c*numerator-2*c**4)/denominator**2.5
                  -5*c**4*numerator/denominator**3.5)/8
    global_value = float(np.dot(weights*j, f))
    shift = float(3/(2*np.sqrt(2))*dc*np.dot(weights*j, derivative))
    b, eta, plane_weight = source_grid(64, 128)
    a, _ = horizon_coefficients(y, radius, b, eta)
    plane_value = float(2*np.dot(plane_weight, radius**3/a**3))
    return dict(global_value=global_value, plane_value=plane_value,
                global_shift=shift, endpoint_shift=endpoint_shift(y, radius),
                scalar_agreement=agrees(global_value, plane_value),
                shift_agreement=agrees(shift, endpoint_shift(y, radius)))


def agrees(a, b):
    return bool(abs(a-b) <= 1e-10+1e-7*max(abs(a), abs(b)))


def numerical_controls():
    cases = []
    for y in (0., .5, 1.):
        grids = []
        for ns, nphi, nv in GRIDS:
            endpoint = endpoint_shift(y, ns=ns, nphi=nphi)
            direct = integrated_shift(y, ns=ns, nphi=nphi, nv=nv)
            grids.append(dict(ns=ns, nphi=nphi, nv=nv, endpoint=endpoint,
                              direct=direct, absolute_difference=abs(direct-endpoint),
                              agreement=agrees(direct, endpoint)))
        cases.append(dict(y=y, grids=grids,
                          source_converged=agrees(grids[-1]['endpoint'], grids[-2]['endpoint']),
                          reflection_error=abs(endpoint_shift(-y)-grids[-1]['endpoint']),
                          semicircle=endpoint_shift(y, radius=1.),
                          coordinate_kernel_relative_error=coordinate_kernel_error(y),
                          global_coordinate_control=global_source_control(y)))
    b, eta, _ = source_grid(64, 128)
    main = cases[0]['grids'][-1]
    gates = dict(
        direct_endpoint=all(row['agreement'] for c in cases for row in c['grids']),
        source_convergence=all(c['source_converged'] for c in cases),
        reflection=all(c['reflection_error'] < 1e-10 for c in cases),
        semicircle_symmetry=all(abs(c['semicircle']) < 1e-10 for c in cases),
        nontrivial_interval=abs(main['endpoint']) > 1e-8,
        wrong_horizon_factor_rejected=not agrees(2*main['direct'], main['endpoint']),
        coordinate_kernel=all(c['coordinate_kernel_relative_error'] < 1e-11 for c in cases),
        source_gap=bool(np.min(np.abs(eta)) >= np.tanh(.25)),
        compact_chart=bool(np.max(np.sqrt(b*b+eta*eta)) <= 1/np.tanh(.25)),
        global_scalar=all(c['global_coordinate_control']['scalar_agreement'] for c in cases),
        global_shift=all(c['global_coordinate_control']['shift_agreement'] for c in cases),
    )
    return dict(cases=cases, minimum_abs_eta=float(np.min(np.abs(eta))), gates=gates)


def make_report():
    tensors = tensor_identities()
    geometry = horizon_geometry()
    hw_jet = hw_jet_identities()
    numeric = numerical_controls()
    inputs = [PROTOCOL, REVIEW,
              ROOT/'docs/holographic_bulk_metric_argument_20261004.md',
              ROOT/'docs/holographic_bulk_source_compact_protocol_20261001.md',
              ROOT/'docs/holographic_bulk_diagram_source_review_20261001.md',
              ROOT/'data/derived/holographic-bulk-source-v1/report.json',
              ROOT/'scripts/holographic_bulk_metric.py',
              ROOT/'tests/test_holographic_bulk_metric.py']
    gates = dict(tensors)
    gates.update(hw_jet)
    gates.update(numeric['gates'])
    gates.update({k: v for k, v in geometry.items() if isinstance(v, bool)})
    return dict(schema='holographic-bulk-metric-v1',
                provenance={str(p.relative_to(ROOT)): sha(p) for p in inputs},
                primary_sources=archive.sources(),
                conventions=dict(delta=1.5, m_squared=-.75,
                                 source='compact unit T2, ket plus bra',
                                 ball_radius=BALL, component='lowered V_plus / G',
                                 action_vertex_factor=.5, source_leg_factor=-3/np.sqrt(2)),
                tensor_identities=tensors, horizon_geometry=geometry,
                hw_jet=hw_jet, numerical=numeric,
                gates=gates, all_gates_pass=all(gates.values()),
                scope=dict(particular_metric=True, complete_metric=False,
                           horizon_profile=True, particular_hw_jet=True, hw_surface_charge=False,
                           causal_fold_equivalence=False, selected_diagram=False,
                           full_order_G=False, certified_rounding=False,
                           empirical_evidence=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), report)
        print('Metric report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
        print(OUT)
    print(json.dumps(dict(all_gates_pass=report['all_gates_pass'], gates=report['gates']), indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Frozen metric checks failed; report retained')


if __name__ == '__main__':
    main()
