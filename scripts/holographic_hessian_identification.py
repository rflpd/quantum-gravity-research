#!/usr/bin/env python3
"""Challenge the Tomita-form Hessian identity and physical sector normalization."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
import sympy as sp

import holographic_continuum_domain as domain
import holographic_hessian_sources as source
import holographic_modular_moment as moment
import holographic_moving_entropy as moving
import quantum_cubic_remainder as cubic

ROOT = source.ROOT
OUT = source.DERIVED/'report.json'
PROTOCOL = ROOT/'docs/holographic_hessian_protocol_20261001.md'
ARGUMENT = ROOT/'docs/holographic_hessian_argument_20261001.md'
GRID = (8, 12, 12., 16.)
S_VALUES = (.01, .1, 1., 10., 100.)


def g_kernel(value):
    x = np.asarray(value, dtype=float)
    if np.any(~np.isfinite(x)) or np.any(x <= 0):
        raise ValueError('Expected finite positive modular eigenvalues')
    h = x-1
    result = np.empty_like(x)
    small = abs(h) < 1e-5
    result[small] = 1-h[small]/2+h[small]**2/3-h[small]**3/4+h[small]**4/5
    result[~small] = np.log(x[~small])/h[~small]
    return result


def k_kernel(value):
    z = np.abs(np.asarray(value, dtype=float))
    if np.any(~np.isfinite(z)):
        raise ValueError('Expected finite real modular frequencies')
    result = np.empty_like(z)
    small = z < 1e-4
    result[small] = 1-z[small]**2/24+7*z[small]**4/5760
    result[~small] = z[~small]*np.exp(-z[~small]/2)/(-np.expm1(-z[~small]))
    return result


def algebra_control():
    p = np.array([.35, .25, .16, .12, .08, .04])
    sigma = np.diag(p)
    n = len(p)
    index = np.arange(n)
    unitary = np.exp(2j*np.pi*index[:, None]*index[None, :]/n)/np.sqrt(n)
    rng = np.random.default_rng(20261001)
    raw = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
    target = raw@raw.conj().T
    target /= np.trace(target)
    delta = .2*(target-sigma)
    ratios = (p[:, None]/p[None, :]).ravel()
    v = (delta/np.sqrt(p)[None, :]).ravel()
    wrong_v = (delta/np.sqrt(p)[:, None]).ravel()
    rotated_sigma, rotated_delta = unitary.conj().T@sigma@unitary, unitary.conj().T@delta@unitary
    chains = [('scalars', None), ('diagonal', [1]*6), ('2+2+2', [2, 2, 2]),
              ('4+2', [4, 2]), ('full', [6])]
    rows = []
    for name, blocks in chains:
        if blocks is None:
            operators = [np.eye(n)]
            direct = float(abs(np.trace(delta))**2/2)
        else:
            operators, direct, start = [], 0., 0
            for size in blocks:
                section = slice(start, start+size)
                direct += .5*cubic.hessian(rotated_sigma[section, section], rotated_delta[section, section])
                for i in range(start, start+size):
                    for j in range(start, start+size):
                        operators.append(np.outer(unitary[:, i], unitary[:, j].conj()))
                start += size
        columns = np.column_stack([(x*np.sqrt(p)[None, :]).ravel() for x in operators])
        basis, _ = np.linalg.qr(columns, mode='reduced')
        compressed = basis.conj().T@(ratios[:, None]*basis)
        images = []
        for col in basis.T:
            y = col.reshape(n, n)
            images.append((y.conj().T*np.sqrt(p)[None, :]/np.sqrt(p)[:, None]).ravel())
        images = np.column_stack(images)
        antilinear = basis.conj().T@images
        from_tomita = antilinear.T@antilinear.conj()
        eigen, vectors = np.linalg.eigh(compressed)
        projected = basis.conj().T@v
        weights = abs(vectors.conj().T@projected)**2
        kernel = g_kernel(eigen)
        spectral = float(.5*np.dot(weights, kernel))
        integral, integral_error = quad(
            lambda u: .5*np.sum(weights/(eigen*(1-u)+u)),
            0., 1., epsabs=1e-12, epsrel=1e-12)
        wrong_weights = abs(vectors.conj().T@(basis.conj().T@wrong_v))**2
        wrong_orientation = float(.5*np.dot(wrong_weights, kernel))
        projected_global = basis@projected
        wrong_compression = float(.5*np.dot(abs(projected_global)**2, g_kernel(ratios)))
        resolvents = []
        for s in S_VALUES:
            solution = np.linalg.solve(compressed+s*np.eye(len(eigen)), projected)
            value = float(np.vdot(projected, solution).real)
            image = antilinear@solution.conj()
            variational = float(2*np.vdot(projected, solution).real
                                - np.vdot(image, image).real-s*np.vdot(solution, solution).real)
            resolvents.append(dict(s=s, value=value, variational_error=abs(value-variational),
                                   solve_residual=float(np.linalg.norm((compressed+s*np.eye(len(eigen)))@solution-projected))))
        modular_images = ratios[:, None]*basis
        rows.append(dict(name=name, dimension=len(eigen), direct_D2=direct,
                         modular_D2=spectral, positive_integral_D2=float(integral),
                         integral_error_estimate=float(integral_error),
                         direct_error=abs(direct-spectral), integral_error=abs(integral-spectral),
                         tomita_form_error=float(np.linalg.norm(from_tomita-compressed)),
                         tomita_invariance_error=float(np.linalg.norm(images-basis@antilinear)),
                         modular_noninvariance=float(np.linalg.norm(modular_images-basis@(basis.conj().T@modular_images))),
                         wrong_Riesz_error=abs(wrong_orientation-direct),
                         wrong_function_compression_error=abs(wrong_compression-direct),
                         wrong_antilinear_error=float(np.linalg.norm(antilinear.conj().T@antilinear-compressed)),
                         resolvents=resolvents))
    increments = [[rows[j+1]['resolvents'][i]['value']-rows[j]['resolvents'][i]['value']
                   for i in range(len(S_VALUES))] for j in range(len(rows)-1)]
    w = delta/(p[:, None]*p[None, :])**.25
    bounded = float(.5*np.sum(abs(w.ravel())**2*k_kernel(np.log(ratios))))
    return dict(rows=rows, resolvent_increments=increments,
                bounded_kernel_D2=bounded, bounded_kernel_error=abs(bounded-rows[-1]['direct_D2']),
                relative_L2_upper_bound=float(.5*np.sum(abs(w)**2)))


def sector_algebra():
    x, y, a, d = sp.symbols('x y a d', positive=True)
    same = (x/y+y/x)**2/2
    cross = (x*y+1/(x*y))**2/2
    expected_same = 4*((x/y+y/x)/2)**2
    expected_cross = 4*((x*y+1/(x*y))/2)**2
    prefactor = 2*(a*a*2**(2*d-1))**2/(2*sp.pi)**4
    expected = a**4*2**(4*d)/(32*sp.pi**4)
    z, u = sp.symbols('z u', positive=True)
    return dict(same_sector_residual=str(sp.simplify(2*same-expected_same)),
                cross_sector_residual=str(sp.simplify(2*cross-expected_cross)),
                prefactor_residual=str(sp.simplify(prefactor-expected)),
                stieltjes_substitution_residual=str(sp.simplify(
                    1/((1+u/(1-u))*(z+u/(1-u)))/(1-u)**2-1/(z*(1-u)+u))))


def scalar_control(time, center, radius):
    p = moving.parameters(time, center, radius)
    if not 0 < min(p['plus'], p['minus']) <= max(p['plus'], p['minus']) < np.pi/4:
        raise ValueError('The physical L4 strip is required')
    omega, ww, k, kw, density = moving.base_grid(GRID)
    amplitude_squared = (np.sin(p['plus'])*np.sin(p['minus']))**1.5
    measure = ww[:, None]*kw[None, :]/(2*np.pi)**2
    r = np.sqrt(amplitude_squared*4*density*measure).ravel()
    ell = (p['average']*omega[:, None]+p['tilt']*k[None, :]).ravel()
    f = np.concatenate((r*np.exp(ell), r*np.exp(-ell)))
    g = np.concatenate((r*np.exp(-ell), r*np.exp(ell)))
    frequencies = np.repeat(2*np.pi*omega, len(k))
    logs = np.concatenate((-frequencies, frequencies))
    symmetric = (f[:, None]*g[None, :]+g[:, None]*f[None, :])/np.sqrt(2)
    kernel = k_kernel(logs[:, None]+logs[None, :])
    direct = float(.5*np.sum(abs(symmetric)**2*kernel))
    reduced = moving.bulk(time, center, radius, grid=GRID)
    wrong = float(.5*np.sum(abs(np.sqrt(2)*symmetric)**2*kernel))
    return dict(time=time, center=center, radius=radius, grid=GRID,
                direct_pair_D2=direct, reduced_D2=reduced, relative_error=abs(direct/reduced-1),
                wrong_normalization_relative_error=abs(wrong/reduced-1),
                quadrature_accuracy_claimed=False)


def physical_certificates():
    frozen = json.loads(moment.OUT.read_text())
    return [dict(time=r['time'], center=r['center'], radius=r['radius'],
                 previous_D2_quadrature=r['D2'], K4_evaluation=r['K4'],
                 analytic_bound_evaluation=.5*r['K4']**.75,
                 uniform_R9_bound_evaluation=r['uniform_envelope'],
                 illustrative_bound_over_D2_quadrature=.5*r['K4']**.75/r['D2'],
                 exact_D2_identified_in_working_proof=True,
                 rigorous_floating_quadrature_error_bound=False,
                 certified_numeric_interval_for_full_entropy=False) for r in frozen['rows']]


def calculate():
    receipt = source.source()
    symbolic = sector_algebra()
    algebra = algebra_control()
    scalar = [scalar_control(*s) for s in ((.5, .7, .08), (1.5, .7, .04), (.5, -.7, .02))]
    physical = physical_certificates()
    rows = algebra['rows']
    checks = dict(
        symbolic_sector_and_measure=all(s == '0' for s in symbolic.values()),
        restricted_density_identity=all(r['direct_error'] < 2e-11 for r in rows),
        positive_resolvent_integral=all(r['integral_error'] < 2e-11 for r in rows),
        tomita_form_orientation=all(r['tomita_form_error'] < 2e-11 and r['tomita_invariance_error'] < 2e-11 for r in rows),
        noninvariant_intermediate_algebras=all(r['modular_noninvariance'] > 1e-6 for r in rows[1:-1]),
        galerkin_monotonicity=min(min(v) for v in algebra['resolvent_increments']) >= -2e-12,
        hessian_monotonicity=all(b['direct_D2'] >= a['direct_D2']-2e-12 for a, b in zip(rows, rows[1:])),
        variational_identity=all(s['variational_error'] < 2e-11 and s['solve_residual'] < 2e-11 for r in rows for s in r['resolvents']),
        wrong_Riesz_rejected=max(r['wrong_Riesz_error'] for r in rows) > 1e-6,
        wrong_function_compression_rejected=max(r['wrong_function_compression_error'] for r in rows) > 1e-6,
        wrong_antilinear_rejected=max(r['wrong_antilinear_error'] for r in rows) > 1e-6,
        bounded_kernel_identity=algebra['bounded_kernel_error'] < 2e-11,
        L2_bound=algebra['bounded_kernel_D2'] <= algebra['relative_L2_upper_bound']+2e-12,
        physical_sector_identity=all(r['relative_error'] < 2e-11 for r in scalar),
        wrong_bosonic_normalization_rejected=all(r['wrong_normalization_relative_error'] > .5 for r in scalar),
        physical_uniform_bound=all(r['analytic_bound_evaluation'] <= r['uniform_R9_bound_evaluation'] for r in physical),
        numerical_uncertainty_preserved=all(not r['rigorous_floating_quadrature_error_bound'] and not r['certified_numeric_interval_for_full_entropy'] for r in physical))
    paths = [Path(__file__), Path(source.__file__), PROTOCOL, ARGUMENT, Path(domain.__file__),
             Path(cubic.__file__), Path(moving.__file__), Path(moment.__file__), moment.OUT,
             ROOT/'tests/test_entropy_hessian_identification.py',
             ROOT/'docs/holographic_modular_product_argument_20261001.md',
             ROOT/'docs/holographic_continuum_domain_argument_20260930.md',
             ROOT/'docs/holographic_entropy_continuum_transfer_20260930.md',
             ROOT/'data/derived/holographic-modular-product-v1/report.json',
             ROOT/'data/derived/holographic-continuum-domain-v1/report.json']
    return domain.canonical(dict(
        hashes={str(p.relative_to(ROOT)):source.sha(p) for p in paths}, sources=[receipt],
        symbolic=symbolic, algebra_control=algebra, scalar_controls=scalar,
        physical_certificates=physical, checks=checks, all_checks_pass=all(checks.values()),
        scope=dict(proof_status='Working written derivation; not formally verified or externally reviewed',
                   Q_equals_spectral_D2_in_working_proof=True,
                   continuum_entropy_bound_around_exact_D2=True,
                   rigorous_floating_quadrature_error_bound=False,
                   full_entropy_computed=False, empirical_confirmation=False,
                   novelty_established=False, goal_complete=False)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen Hessian report exists')
    report = calculate()
    if args.verify:
        domain.compare(json.loads(OUT.read_text()), report)
        print('Hessian identification numerical replay passed (not a bitwise assertion)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps(report['checks'], indent=2))
    if not report['all_checks_pass']:
        raise SystemExit(1)
