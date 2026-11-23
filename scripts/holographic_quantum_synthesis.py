#!/usr/bin/env python3
"""Combine fixed-order geometry/entropy and challenge the finite-G hierarchy."""

import argparse
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

import holographic_continuum_domain as domain
import holographic_modular_moment as moment
import holographic_moving_entropy as moving
import holographic_quench_control as quench
import holographic_synthesis_sources as source

ROOT = source.ROOT
OUT = source.DERIVED/'report.json'
PROTOCOL = ROOT/'docs/holographic_synthesis_protocol_20261001.md'
ADDENDUM = ROOT/'docs/holographic_synthesis_order_addendum_20261001.md'
ARGUMENT = ROOT/'docs/holographic_synthesis_argument_20261001.md'


def assemble(epsilon, boundary, area, bulk, d2, bound):
    if not all(np.isfinite(x) for x in (epsilon, boundary, area, bulk, d2, bound)):
        raise ValueError('Finite parameters required')
    if not 0 <= epsilon <= 1 or d2 < 0 or bound < 0:
        raise ValueError('Require convex mixture and nonnegative D2 and envelope')
    geometric = epsilon*(area+bulk)-epsilon**2*d2
    boundary_route = epsilon*boundary-epsilon**2*d2
    error = epsilon**3*bound
    return dict(epsilon=epsilon, geometric_approximation=geometric,
                boundary_approximation=boundary_route, route_difference=abs(geometric-boundary_route),
                analytic_envelope_evaluation=error,
                illustrative_lower=boundary_route-error, illustrative_upper=boundary_route+error,
                rigorous_numeric_interval=False, higher_G_enclosed=False,
                independent_full_entropy_calculation=False)


def symbolic_controls():
    e, a, km, kb, d2, b, g, r, pp, pm = sp.symbols('e a km kb d2 b G R Pp Pm', positive=True)
    displacement = g*sp.Symbol('eta', real=True)
    shift_area = sp.Symbol('A2')*displacement**2/(8*g)
    shift_bulk = sp.Symbol('S1')*displacement
    ell, central, beta = sp.symbols('ell central beta', positive=True)
    thermal = central*sp.pi**2*ell**2/(18*beta**2)-central*sp.log(sp.sinh(sp.pi*ell/beta)/(sp.pi*ell/beta))/3
    coefficient = sp.expand(sp.series(thermal, ell, 0, 6).removeO()).coeff(ell, 4)
    stress_thermal = 2*(central*sp.pi**2/(6*beta**2))**2/(30*central)
    leading_stress = (2*r)**4/(30*central)*((3/pp**2)**2+(3/pm**2)**2)
    stress_g = sp.simplify(leading_stress.subs(central, 3/(2*g)))
    scalar = sp.Rational(1024, 35)*r**6/(pp*pm)**3
    ratio = sp.Rational(7, 64)*g/r**2*(pm**3/pp+pp**3/pm)
    return dict(
        synthesis_residual=str(sp.simplify((e*(a+km)-e**2*d2).subs(a, kb-km)-(e*kb-e**2*d2))),
        quadratic_mixture_residual=str(sp.simplify(sp.diff(e*kb-e**2*d2, e, 2)+2*d2)),
        cubic_envelope_residual=str(sp.simplify(sp.diff(e**3*b, e, 3)-6*b)),
        area_displacement_G0=str(sp.expand(shift_area).coeff(g, 0)),
        bulk_displacement_G0=str(sp.expand(shift_bulk).coeff(g, 0)),
        thermal_stress_residual=str(sp.simplify(coefficient-stress_thermal)),
        stress_quench_residual=str(sp.simplify(stress_g-sp.Rational(16, 5)*g*r**4*(pp**-4+pm**-4))),
        ratio_residual=str(sp.simplify(stress_g/scalar-ratio)),
        centered_ratio_residual=str(sp.simplify(ratio.subs({pp:1, pm:1})-sp.Rational(7, 32)*g/r**2)),
        thermal_quartic_coefficient=str(coefficient))


def thermal_control():
    rows = []
    with mp.workdps(60):
        for ell in ('.04', '.02', '.01'):
            x = mp.pi*mp.mpf(ell)
            direct = x*x/18-mp.log(mp.sinh(x)/x)/3
            leading = x**4/540
            rows.append(dict(length_over_beta=ell, entropy_over_c=mp.nstr(direct, 50),
                             quartic_over_c=mp.nstr(leading, 50),
                             remainder=mp.nstr(abs(direct-leading), 50)))
        ratios = [float(mp.mpf(a['remainder'])/mp.mpf(b['remainder'])) for a, b in zip(rows, rows[1:])]
    return dict(rows=rows, sixth_power_ratios=ratios)


def hierarchy(time, center, radius, bound):
    quench.validate(1.5, time, center, radius, 1.)
    if not np.isfinite(bound) or bound < 0:
        raise ValueError('Finite nonnegative envelope required')
    pp, pm = (center+time)**2+1, (center-time)**2+1
    stress_per_G = (16/5)*radius**4*(pp**-4+pm**-4)
    scalar = moving.prediction(time, center, radius)['leading']
    coefficient = (7/64)/radius**2*(pm**3/pp+pp**3/pm)
    return dict(leading_stress_per_G=stress_per_G, leading_scalar=scalar,
                stress_to_scalar_ratio_per_G=stress_per_G/scalar,
                ratio_formula_error=abs(stress_per_G/scalar/coefficient-1),
                G_at_leading_scalar_equality=scalar/stress_per_G,
                G_at_scalar_envelope_equality=bound/stress_per_G,
                epsilon_for_thresholds=1.,
                diagnostic_only=True, all_higher_G_terms_bounded=False)


def calculate():
    sources = source.sources()
    symbolic, thermal = symbolic_controls(), thermal_control()
    prior = json.loads(moment.OUT.read_text())
    rows = []
    for old in prior['rows']:
        t, c, r = old['time'], old['center'], old['radius']
        obs = quench.observables(1.5, t, c, r, order=64)
        bound = .5*old['K4']**.75
        assemblies = [assemble(e, obs['boundary'], obs['area'], obs['bulk'], old['D2'], bound)
                      for e in (.25, .5, 1.)]
        rows.append(dict(time=t, center=c, radius=r, observables=obs,
                         modular_relative_error=abs((obs['area']+obs['bulk'])/obs['boundary']-1),
                         primitive_relative_error=abs(quench.boundary_closed(1.5, t, c, r)/obs['boundary']-1),
                         previous_D2=old['D2'], assemblies=assemblies,
                         wrong_linear_D2_relative_errors=[abs(e*old['D2']/(e**2*old['D2'])-1) for e in (.25, .5)],
                         hierarchy=hierarchy(t, c, r, bound)))
    checks = dict(
        exact_order_algebra=all(v == '0' for k, v in symbolic.items() if k != 'thermal_quartic_coefficient'),
        independent_thermal_remainder=all(60 < v < 68 for v in thermal['sixth_power_ratios']),
        same_order_modular_identity=all(r['modular_relative_error'] < 1e-10 for r in rows),
        independent_boundary_primitive=all(r['primitive_relative_error'] < 1e-10 for r in rows),
        assembled_routes=all(a['route_difference'] < 1e-12 for r in rows for a in r['assemblies']),
        wrong_mixture_scaling_rejected=all(v > .1 for r in rows for v in r['wrong_linear_D2_relative_errors']),
        stress_hierarchy_normalization=all(r['hierarchy']['ratio_formula_error'] < 1e-12 for r in rows),
        positive_crossover=all(r['hierarchy']['G_at_leading_scalar_equality'] > 0 for r in rows),
        scope_limits_preserved=all(not a['rigorous_numeric_interval'] and not a['higher_G_enclosed']
                                   and not a['independent_full_entropy_calculation'] for r in rows for a in r['assemblies']))
    paths = [Path(__file__), Path(source.__file__), PROTOCOL, ADDENDUM, ARGUMENT,
             ROOT/'tests/test_entropy_quantum_synthesis.py', Path(quench.__file__), Path(moving.__file__),
             moment.OUT, ROOT/'docs/holographic_quench_protocol_20260930.md',
             ROOT/'docs/holographic_hessian_argument_20261001.md',
             ROOT/'data/derived/holographic-hessian-identification-v1/report.json',
             ROOT/'data/derived/holographic-quantum-quench-v1/report.json',
             ROOT/'data/derived/holographic-moving-entropy-v1/report.json']
    return domain.canonical(dict(hashes={str(p.relative_to(ROOT)):source.sha(p) for p in paths},
        sources=sources, symbolic=symbolic, thermal_control=thermal, rows=rows,
        checks=checks, all_checks_pass=all(checks.values()),
        scope=dict(leading_G0_synthesis=True, full_finite_G_entropy_certified=False,
                   continuum_proof_formally_verified=False, empirical_confirmation=False,
                   external_review_obtained=False, novelty_established=False,
                   current_community_open_question_qualified=False, goal_complete=False)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen synthesis report exists')
    report = calculate()
    if args.verify:
        domain.compare(json.loads(OUT.read_text()), report)
        print('Quantum synthesis canonical numerical replay passed (not bitwise equality)')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps(report['checks'], indent=2))
    if not report['all_checks_pass']:
        raise SystemExit(1)
