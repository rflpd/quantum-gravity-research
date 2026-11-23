#!/usr/bin/env python3
"""Derive source-anchored photon-sphere and eikonal geometric controls."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import sympy as sp

from geometry_bridge_benchmark import ROOT, digest

CONFIG = ROOT / 'config/discovery_matyjasek_photon_sphere_v1.json'
CONTRACT = ROOT / 'docs/matyjasek_photon_sphere_contract_20260927.md'
CONFIG_HASH = 'b0fb39192368f6331c3dd9f71a17b055aee505206265acf69e91aabb2c10bddb'
CONTRACT_HASH = 'ea3ed6c846981313d0c48504ade3e0be84e8e830915de63a49f6b2e1407a2a06'
EVIDENCE = ROOT / 'data/derived/curved-heavy-kernel-v1/evidence.json'
RSET_REPORT = ROOT / 'data/derived/matyjasek-rset-v1/report.json'


def load_inputs():
    config = json.loads(CONFIG.read_text())
    if digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen photon-sphere config changed')
    if digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen photon-sphere contract changed')
    if digest(Path(config['source_pdf']).read_bytes()) != config['source_pdf_sha256']:
        raise ValueError('Source PDF hash changed')
    evidence = json.loads(EVIDENCE.read_text())
    if digest(EVIDENCE.read_bytes()) != config['upstream_evidence_sha256']:
        raise ValueError('Upstream evidence report changed')
    if not evidence['all_markers_found']:
        raise ValueError('Upstream source evidence gate is not passed')
    rset = json.loads(RSET_REPORT.read_text())
    if digest(RSET_REPORT.read_bytes()) != config['upstream_rset_sha256']:
        raise ValueError('Upstream RSET report changed')
    if not rset['all_checks_pass']:
        raise ValueError('Upstream RSET control is not passed')
    return config, evidence, rset


def first_order(expr, e):
    return sp.simplify(sp.diff(expr, e).subs(e, 0))


def sourced_metric():
    r, eta, e = sp.symbols('r eta e')
    f = 1 - 2 / r
    p = ((sp.Rational(22, 3) / r - 4) * eta
         - sp.Rational(313, 756) / r + sp.Rational(19, 84))
    f1 = p / (5 * r**6)
    q = (sp.Rational(7, 15) * eta - sp.Rational(13, 504)) / r**6
    # Expand the source's F*exp(2 e q) form only after retaining O(e).
    n1 = sp.simplify(f1 + 2 * f * q)
    F = f + e * f1
    N = f + e * n1
    return r, eta, e, f, p, q, F, N, n1


def geometric_controls():
    r, eta, e, f, p, q, F, N, n1 = sourced_metric()
    drc = sp.symbols('drc')
    rc = 3 + e * drc
    potential = N / r**2
    stationarity = sp.series(sp.diff(potential, r).subs(r, rc), e, 0, 2).removeO()
    drc_value = sp.solve(sp.Eq(sp.expand(stationarity).coeff(e, 1), 0), drc)[0]
    rc = 3 + e * drc_value

    omega_sq = sp.series((N / r**2).subs(r, rc), e, 0, 2).removeO()
    omega_sq_0 = sp.simplify(omega_sq.subs(e, 0))
    delta_omega_relative = sp.simplify(
        sp.expand(omega_sq).coeff(e, 1) / omega_sq_0 / 2)

    U2 = sp.diff(potential, r, 2)
    lambda_sq = sp.series((-F * r**2 * U2 / 2).subs(r, rc), e, 0, 2).removeO()
    lambda_sq_0 = sp.simplify(lambda_sq.subs(e, 0))
    delta_lambda_relative = sp.simplify(
        sp.expand(lambda_sq).coeff(e, 1) / lambda_sq_0 / 2)

    drh = sp.symbols('drh')
    rh = 2 + e * drh
    horizon = sp.series(N.subs(r, rh), e, 0, 2).removeO()
    drh_value = sp.solve(sp.Eq(sp.expand(horizon).coeff(e, 1), 0), drh)[0]
    rh = 2 + e * drh_value
    beta = 4 * sp.pi / sp.sqrt(
        sp.diff(N, r).subs(r, rh) * sp.diff(F, r).subs(r, rh))
    beta_series = sp.series(beta, e, 0, 2).removeO()
    beta_0 = sp.simplify(beta_series.subs(e, 0))
    delta_beta = sp.simplify(sp.expand(beta_series).coeff(e, 1))

    return {
        'symbols': {'coordinate': 'r', 'coupling_parameter': 'eta=xi-1/6',
                    'formal_backreaction': 'e=epsilon/(pi*m^2), M=1'},
        'metric': {'f': str(f), 'P_r_1': str(p), 'q': str(q),
                   'F_first_order': str(F), 'N_first_order': str(N),
                   'N1': str(n1)},
        'photon_sphere': {
            'classical_radius': '3',
            'delta_radius_coefficient': str(drc_value),
            'equation': 'd(N/r^2)/dr=0'},
        'eikonal': {
            'Omega0': str(sp.sqrt(omega_sq_0)),
            'lambda_squared_0': str(lambda_sq_0),
            'delta_Omega_over_Omega0_coefficient': str(delta_omega_relative),
            'delta_lambda_over_lambda0_coefficient': str(delta_lambda_relative),
            'lyapunov_formula': '-F_c*r_c^2*(d^2(N/r^2)/dr^2)_c/2'},
        'horizon': {
            'classical_radius': '2',
            'delta_radius_coefficient': str(drh_value),
            'beta0': str(beta_0),
            'delta_beta_coefficient': str(delta_beta),
            'source_eq37_m2_coefficient': '-pi/30240',
            'beta_crosscheck': sp.simplify(delta_beta + sp.pi / 30240) == 0}}


def coupling_controls(config, controls):
    eta_symbol = sp.symbols('eta')
    rows = []
    for xi_text in config['couplings']:
        xi = sp.Rational(xi_text)
        eta = xi - sp.Rational(1, 6)
        row = {'xi': str(xi), 'eta': str(eta)}
        for name, expression in (
                ('delta_radius_coefficient', controls['photon_sphere']['delta_radius_coefficient']),
                ('delta_horizon_radius_coefficient', controls['horizon']['delta_radius_coefficient'])):
            row[name] = str(sp.sympify(expression).subs(eta_symbol, eta))
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.verify and not (ROOT / 'data/derived/matyjasek-photon-sphere-v1/report.json').is_file():
        raise FileNotFoundError('No saved photon-sphere report to verify')
    if not args.run and not args.verify:
        parser.error('choose --run or --verify')
    config, evidence, rset = load_inputs()
    controls = geometric_controls()
    rows = coupling_controls(config, controls)
    all_checks_pass = (
        controls['horizon']['beta_crosscheck']
        and controls['eikonal']['delta_Omega_over_Omega0_coefficient'] == '1/1102248'
        and controls['eikonal']['delta_lambda_over_lambda0_coefficient'] == '-13/5511240')
    result = {
        'status': 'SOURCED_PHOTON_SPHERE_EIKONAL_CONTROLS_PASS',
        'all_checks_pass': all_checks_pass,
        'source': {
            'pdf': config['source_pdf'],
            'pdf_sha256': config['source_pdf_sha256'],
            'equations': config['source_equations'],
            'upstream_evidence_status': evidence['status'],
            'upstream_rset_status': rset['status']},
        'normalization': config['normalization'],
        'controls': controls,
        'coupling_controls': rows,
        'decision': {
            'published_background_geometric_benchmark': True,
            'retarded_gravitational_kernel_available': False,
            'physical_gravitational_QNM_shift': None,
            'string_or_M_theory_completion': None,
            'new_physics_claim': False,
            'implication': 'The sourced static backreaction metric gives exact first-order photon-sphere, eikonal-geometric, horizon-radius and period controls. These do not determine a retarded gravitational QNM shift or a new theory.'},
        'limitations': [
            'The formal parameter e is symbolic and no physical mass or coupling strength is assigned.',
            'The eikonal quantities are geometric null-orbit benchmarks, not solved gravitational QNMs.',
            'The source is a large-mass local DeWitt-Schwinger approximation and omits nonlocal particle creation.',
            'The metric response is a static source branch; no curved finite-mass retarded kernel is supplied.',
            'No string/M-theory compactification, extra-dimensional mode spectrum, or observational fit is performed.'],
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'config_sha256': CONFIG_HASH,
        'contract_sha256': CONTRACT_HASH,
        'script_sha256': digest(Path(__file__).read_bytes()),
        'sympy': sp.__version__}
    out = ROOT / 'data/derived/matyjasek-photon-sphere-v1/report.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    if args.verify:
        saved = json.loads(out.read_text())
        for key in ('status', 'all_checks_pass', 'source', 'normalization', 'controls',
                    'coupling_controls', 'decision', 'limitations', 'config_sha256',
                    'contract_sha256', 'script_sha256', 'sympy'):
            if saved.get(key) != result.get(key):
                raise AssertionError(f'saved report mismatch at {key}')
        print('VERIFY: PASS')
        return
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'report': str(out.relative_to(ROOT)),
                      'status': result['status'],
                      'all_checks_pass': result['all_checks_pass']}, indent=2))


if __name__ == '__main__':
    main()
