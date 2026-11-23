#!/usr/bin/env python3
"""Full separated-source Einstein response; not a regulated entropy graph."""
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import hashlib
import json
import math
import multiprocessing
from pathlib import Path
import time

import mpmath as mp
import numpy as np
from scipy.integrate import quad
import sympy as sp

from holographic_json_records import write, show

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/holographic-bulk-crossed-metric-v1'
TRACE = ROOT / 'data/derived/holographic-bulk-crossed-trace-exchange-v1'
POINTS = ((1., .5, 0., 0.), (1., .3, .1, .2), (1., 1.2, -.4, .7),
          (1., .15, -.45, .12), (1., 2., .8, -.3),
          (.7, .4, -.2, .5), (2.3, .7, .3, -.4))
CASES = tuple((d, 50) for d in ('.2', '.05', '.01', '.001', '.00001')) + (
    ('.01', 80), ('.00001', 80))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    names = [
        'scripts/holographic_bulk_crossed_metric.py',
        'scripts/holographic_json_records.py',
        'scripts/holographic_mixed_metric.py',
        'scripts/sgb_linear_metric_operator.py',
        'docs/holographic_bulk_crossed_metric_argument_20261024.md',
        'docs/holographic_bulk_crossed_metric_protocol_20261024.md',
        'docs/holographic_bulk_crossed_trace_exchange_review_20261024.md',
        'data/derived/holographic-bulk-crossed-trace-exchange-v1/report.json',
        'data/derived/holographic-bulk-crossed-trace-exchange-v1/parameter-cases.json',
    ]
    return {name: sha(ROOT / name) for name in names}


def relative(a, b, floor=1e-14):
    a, b = np.asarray(a), np.asarray(b)
    return float(np.linalg.norm(a-b) / max(np.linalg.norm(a), np.linalg.norm(b), floor))


def mixed_ricci(jets):
    """General 3D metric jets; all coordinate derivatives retained."""
    g, dg, ddg = jets
    gi = np.linalg.inv(g)
    dgi = -np.einsum('ab,ebc,cd->ead', gi, dg, gi)
    gamma = np.zeros((3, 3, 3), dtype=g.dtype)
    dgamma = np.zeros((3, 3, 3, 3), dtype=g.dtype)
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    h = dg[b, d, c] + dg[c, d, b] - dg[d, b, c]
                    gamma[a, b, c] += .5 * gi[a, d] * h
                    for e in range(3):
                        dh = ddg[e, b, d, c] + ddg[e, c, d, b] - ddg[e, d, b, c]
                        dgamma[e, a, b, c] += .5 * (dgi[e, a, d] * h + gi[a, d] * dh)
    ricci = np.zeros((3, 3), dtype=g.dtype)
    for b in range(3):
        for d in range(3):
            ricci[b, d] = sum(
                dgamma[a, a, d, b] - dgamma[d, a, a, b]
                + sum(gamma[a, a, e] * gamma[e, d, b]
                      - gamma[a, d, e] * gamma[e, a, b] for e in range(3))
                for a in range(3))
    return ricci @ gi


def einstein_variation(base, hjets, step=1e-25):
    values = [b + 1j*step*h for b, h in zip(base, hjets)]
    ric = mixed_ricci(values).imag / step
    return ric - .5*np.trace(ric)*np.eye(3)


def unpack(values):
    v = np.asarray(values)
    return [v[:9].reshape(3, 3), v[9:36].reshape(3, 3, 3),
            v[36:].reshape(3, 3, 3, 3)]


def compile_jets(matrix, coords, parameters):
    values = list(matrix)
    values += [sp.diff(v, q) for q in coords for v in matrix]
    values += [sp.diff(v, q, w) for q in coords for w in coords for v in matrix]
    return sp.lambdify(parameters, values, 'numpy', cse=True)


@lru_cache(maxsize=1)
def poincare_functions():
    z, x, y, R = sp.symbols('z x y R', positive=True)
    coords = (z, x, y)
    db, dc = z*z+(x+R/2)**2+y*y, z*z+(x-R/2)**2+y*y
    A = db*dc/(R*R*z*z)
    eta = sp.log(db/dc)/2
    da = sp.Matrix([sp.diff(A, q) for q in coords])
    de = sp.Matrix([sp.diff(eta, q) for q in coords])
    h = -6/R**3*de*de.T + 3/(2*R**3*A**sp.Rational(5, 2)*(sp.sqrt(A)+1))*da*da.T
    conf = -A**(-sp.Rational(3, 2))/R**3 * sp.eye(3)/z**2
    return (compile_jets(h, coords, (R, z, x, y)),
            compile_jets(conf, coords, (R, z, x, y)))


def background(z):
    g = np.eye(3)/z**2
    dg, ddg = np.zeros((3, 3, 3)), np.zeros((3, 3, 3, 3))
    dg[0], ddg[0, 0] = -2*np.eye(3)/z**3, 6*np.eye(3)/z**4
    return [g, dg, ddg]


def canonical(R, z, x, y):
    db, dc = z*z+(x+R/2)**2+y*y, z*z+(x-R/2)**2+y*y
    b, c = (z/db)**1.5/math.sqrt(2*math.pi), (z/dc)**1.5/math.sqrt(2*math.pi)
    e = np.array([1/z, 0., 0.])
    ub = 1.5*b*(e-2*np.array([z, x+R/2, y])/db)
    uc = 1.5*c*(e-2*np.array([z, x-R/2, y])/dc)
    g = np.eye(3)/z**2
    stress = (np.outer(ub, uc)+np.outer(uc, ub))/2 - .5*g*(z*z*np.dot(ub, uc)-.75*b*c)
    A = db*dc/(R*R*z*z)
    return stress, A, b*c


def point_case(config):
    R, z, x, y = config
    hf, cf = poincare_functions()
    base = background(z)
    hj, cj = unpack(hf(*config)), unpack(cf(*config))
    stress, A, F = canonical(*config)
    target = 8*math.pi*z*z*stress
    actual = einstein_variation(base, hj)
    other_step = einstein_variation(base, hj, 1e-20)
    finite = []
    for step in (1e-5, 5e-6):
        rp = mixed_ricci([b+step*h for b, h in zip(base, hj)])
        rm = mixed_ricci([b-step*h for b, h in zip(base, hj)])
        v = (rp-rm)/(2*step)
        finite.append(relative(v-.5*np.trace(v)*np.eye(3), actual))
    gauge = [np.diag([4., -2., -2.]), np.zeros((3, 3, 3)), np.zeros((3, 3, 3, 3))]
    C = R**(-3)/(2*math.pi)
    contraction = np.sum(stress*hj[0])*z**4
    contraction_expected = 9*math.pi*C*C*A**(-2.5)*(3-2/math.sqrt(A))
    return dict(point=config, A=A, metric=hj[0].tolist(), source=stress.tolist(),
                einstein=actual.tolist(), target=target.tolist(),
                einstein_error=relative(actual, target),
                step_error=relative(actual, other_step), finite_difference_errors=finite,
                background_error=relative(mixed_ricci(base), -2*np.eye(3)),
                pure_gauge_residual=float(np.linalg.norm(einstein_variation(base, gauge))),
                trace_only_full_equation_error=relative(einstein_variation(base, cj), target),
                stress_trace_error=relative(z*z*np.trace(stress), 2.25*F/A),
                contraction=contraction, contraction_expected=contraction_expected,
                contraction_error=relative(contraction, contraction_expected))


def radial_and_boundary_checks():
    from holographic_mixed_metric import metric as old_metric
    from holographic_bulk_constraints import pack_metric, einstein
    from sgb_linear_metric_operator import linear_action
    r = sp.symbols('r', positive=True)
    A = 1+r*r
    # Old helper orders coordinates phi, eta, r, inert; both physical signs Euclidean.
    bg = sp.diag(r*r, A, 1/A, 1)
    hh = sp.diag(0, -6, 6*(1-1/sp.sqrt(A))/A**2, 0)
    funcs = [sp.lambdify(r, list(m)+list(m.diff(r))+list(m.diff(r, 2)), 'numpy', cse=True)
             for m in (bg, hh)]
    radial = []
    for rv in (.1, .7, 2., 5.):
        jet = []
        zero = np.zeros((4, 4))
        for f in funcs:
            g, dr, drr = np.asarray(f(rv)).reshape(3, 4, 4)
            jet.append(pack_metric(g, zero, dr, zero, zero, drr))
        av = 1+rv*rv
        F = av**(-1.5)/(2*math.pi)
        ss = np.diag([rv*rv*F*(-.75+2.25/av), -.75*av*F, 1.5*F/av])
        target = 8*math.pi*ss@np.diag([1/rv**2, 1/av, av])
        got = einstein(linear_action(*jet))
        previous = old_metric(0, 0., rv)[0]
        known = np.array([-.5*previous[5], .5*previous[10]])
        direct = np.array([-6., 6*(1-1/math.sqrt(av))/av**2])
        radial.append(dict(r=rv, einstein_error=relative(got, target),
                           primary_metric_error=relative(direct, known)))
    x, y = sp.symbols('x y', real=True)
    eta0 = sp.log(((x+sp.Rational(1, 2))**2+y*y)/((x-sp.Rational(1, 2))**2+y*y))/2
    v = sp.Matrix([sp.diff(eta0, q) for q in (x, y)])
    g2 = -6*(v*v.T-sp.eye(2)*(v.dot(v))/2)
    trace = sp.simplify(sp.trace(g2))
    divergence = [sp.factor(sp.diff(g2[0, j], x)+sp.diff(g2[1, j], y)) for j in range(2)]
    # 2h/d_bc and -2pi T_ww with T_ww=g2_ww/(8pi G); R=G=d_bc=1.
    ward = -(g2[0, 0]-g2[1, 1]-2*sp.I*g2[0, 1])/8
    expected = sp.Rational(3, 4)/((x+sp.I*y+sp.Rational(1, 2))**2*(x+sp.I*y-sp.Rational(1, 2))**2)
    ward_residual = sp.factor(ward-expected)
    vf = sp.lambdify((x, y), v, 'numpy')
    gf = sp.lambdify((x, y), g2, 'numpy')
    hf = poincare_functions()[0]
    boundary = []
    for xv, yv in ((0., .7), (.8, .4), (-1.1, -.3)):
        vv = np.asarray(vf(xv, yv)).ravel()
        target = np.asarray(gf(xv, yv))
        errors = []
        for zv in (.01, .001, .0001):
            h = unpack(hf(1., zv, xv, yv))[0]
            leading_fg = h[1:, 1:] + 3*np.dot(vv, vv)*np.eye(2)
            errors.append(relative(leading_fg, target))
        boundary.append(dict(x=xv, y=yv, errors=errors))
    return dict(radial=radial, boundary=boundary,
                symbolic_trace=str(trace), symbolic_divergence=list(map(str, divergence)),
                symbolic_ward_residual=str(ward_residual))


def beta_case(config):
    delta_string, digits = config
    mp.mp.dps = digits
    delta = mp.mpf(delta_string)
    s = delta*delta
    panels = sorted(set([mp.mpf(0), s, delta, mp.mpf('.01'), mp.mpf('.1'), mp.mpf('.5')]))
    panels = [p for p in panels if p <= mp.mpf('.5')]
    values = []
    for p in (mp.mpf('2.5'), mp.mpf(3)):
        def integrand(t):
            w = t*(1-t)
            if w == 0:
                return mp.mpf(0)
            q = w/(s+w)
            beta = q**3/3-q**4/4 if p == 3 else mp.betainc(p, p-1, 0, q)
            return beta/w
        value = mp.pi*mp.gamma(2*p-1)/mp.gamma(p)**2*mp.quad(integrand, panels)
        values.append(value)
    B = 9/(4*mp.pi)*(3*values[0]-2*values[1])
    prior = json.loads((TRACE/'parameter-cases.json').read_text())
    ref = next(q for q in prior if q['delta'] == delta_string and q['digits'] == digits)
    H = mp.mpf(ref['parameter'][1])
    norm = lambda q: mp.nstr(q, digits-5)
    return dict(delta=delta_string, digits=digits, J_5_over_2=norm(values[0]),
                J_3=norm(values[1]), B_over_G=norm(B),
                J3_prior_relative_error=float(abs(values[1]/(4*mp.pi**2*H)-1)),
                logarithm_subtracted=norm(B-mp.mpf('4.5')*mp.log(1/delta)),
                finite_limit_error=float(abs(B-mp.mpf('4.5')*mp.log(1/delta)+mp.mpf('1.875'))))


def geodesic_integral(delta, tolerance):
    K, star = 1/(2*delta), 4*delta/(1+4*delta*delta)
    def outer(u):
        root = math.sqrt(max(0., 1-u*u))
        phi0 = math.acos(max(-1., min(1., (K*u-1)/root))) if u < star else 0.
        width = math.pi-phi0
        def inner(t):
            phi = phi0+width*t*t
            q = K*u-root*math.cos(phi)
            return 2*math.acosh(max(1., q))*2*width*t
        angle = 2*quad(inner, 0., 1., epsabs=tolerance, epsrel=tolerance, limit=150)[0]
        return u*u*(3-2*u)*angle
    a, ea = quad(outer, 0., star, epsabs=tolerance, epsrel=tolerance, limit=150)
    b, eb = quad(outer, star, 1., epsabs=tolerance, epsrel=tolerance, limit=150)
    return dict(delta=delta, tolerance=tolerance, B_over_G=9/(4*math.pi)*(a+b),
                outer_reported_absolute_error=9/(4*math.pi)*(ea+eb))


def main():
    start = time.monotonic()
    before = inputs()
    OUT.mkdir(parents=True, exist_ok=False)
    print('Compiling analytic Poincare metric jets.', flush=True)
    poincare_functions()
    print('Evaluating independent curvature, boundary and integral checks.', flush=True)
    with ProcessPoolExecutor(max_workers=7, mp_context=multiprocessing.get_context('fork')) as pool:
        metric_futures = [pool.submit(point_case, c) for c in POINTS]
        beta_futures = [pool.submit(beta_case, c) for c in CASES]
        boundary_future = pool.submit(radial_and_boundary_checks)
        geo_futures = [pool.submit(geodesic_integral, d, t) for d in (.2, .05) for t in (1e-8, 1e-10)]
        metrics = [f.result() for f in metric_futures]
        write(OUT/'metric-points.json', metrics)
        boundary = boundary_future.result()
        write(OUT/'boundary-primary-checks.json', boundary)
        betas = [f.result() for f in beta_futures]
        write(OUT/'finite-pairings.json', betas)
        geos = [f.result() for f in geo_futures]
        write(OUT/'geodesic-integrals.json', geos)
    mp.mp.dps = 80
    precision = []
    for d in ('.01', '.00001'):
        lo, hi = [r for r in betas if r['delta'] == d]
        precision.append(float(abs(mp.mpf(lo['B_over_G'])/mp.mpf(hi['B_over_G'])-1)))
    geo_checks = []
    for d in (.2, .05):
        lo, hi = [r for r in geos if r['delta'] == d]
        reference = float(next(r['B_over_G'] for r in betas if float(r['delta']) == d))
        geo_checks.append(dict(delta=d, direct_error=relative(hi['B_over_G'], reference),
                               refinement=relative(lo['B_over_G'], hi['B_over_G'])))
    source = json.loads((TRACE/'report.json').read_text())['source_projection']
    N, L = source['norm'], source['log_distance_moment']
    projected = dict(norm=N, log_distance_moment=L,
                     coefficient_log_inverse_epsilon=9*N,
                     finite_part_in_one_sided_convention=9*L-3.75*N)
    finest = next(r for r in betas if r['delta'] == '.00001' and r['digits'] == 80)
    gates = dict(
        full_poincare_einstein=max(r['einstein_error'] for r in metrics) < 1e-9,
        complex_step=max(r['step_error'] for r in metrics) < 1e-10,
        real_step=max(r['finite_difference_errors'][-1] for r in metrics) < 1e-6,
        background_and_pure_gauge=max(max(r['background_error'], r['pure_gauge_residual']) for r in metrics) < 1e-10,
        trace_only_negative_control=max(r['trace_only_full_equation_error'] for r in metrics[1:]) > 1e-3,
        source_trace_and_pairing=max(max(r['stress_trace_error'], r['contraction_error']) for r in metrics) < 1e-10,
        radial_einstein_and_primary=max(max(r['einstein_error'], r['primary_metric_error']) for r in boundary['radial']) < 1e-10,
        boundary_limit=max(r['errors'][-1] for r in boundary['boundary']) < 1e-6,
        separated_ward=(boundary['symbolic_trace'] == '0' and boundary['symbolic_divergence'] == ['0', '0'] and boundary['symbolic_ward_residual'] == '0'),
        beta_precision=max(precision) < 1e-35,
        prior_J3=max(r['J3_prior_relative_error'] for r in betas) < 1e-35,
        predicted_finite_part=finest['finite_limit_error'] < 1e-7,
        independent_geodesic_pairing=max(max(r['direct_error'], r['refinement']) for r in geo_checks) < 1e-6,
        inputs_unchanged=inputs() == before,
    )
    artifacts = {p.name: sha(p) for p in sorted(OUT.glob('*.json'))}
    report = dict(inputs=before, gates=gates, all_pass=all(gates.values()),
                  maximum_einstein_error=max(r['einstein_error'] for r in metrics),
                  maximum_real_step_error=max(r['finite_difference_errors'][-1] for r in metrics),
                  precision_comparisons=precision, geodesic_checks=geo_checks,
                  finest_pairing=finest, source_projection=projected,
                  workers=7, seconds=time.monotonic()-start, artifacts=artifacts,
                  scope='Full local crossed-source Einstein solution and one-sided pairing; not a reciprocal regulated modular covariance or entropy',
                  common_covariance_regulator_identified=False,
                  selected_modular_volume_and_surface_complete=False,
                  composite_renormalization_complete=False,
                  independent_bulk_entropy_complete=False, new_physics_established=False)
    write(OUT/'report.json', report)
    show(report)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
