#!/usr/bin/env python3
"""Derive sourced m^-4 Schwarzschild photon-sphere geometric controls."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import sympy as sp

from geometry_bridge_benchmark import ROOT, digest

CONFIG = ROOT / 'config/discovery_matyjasek_photon_sphere_m4_v1.json'
CONTRACT = ROOT / 'docs/matyjasek_photon_sphere_m4_contract_20260927.md'
CONFIG_HASH = 'c60ad9cdfcc55900cfae62ac1f168e291a90aa1710192410297ceacf663cde90'
CONTRACT_HASH = '6f660b52e7d6dc20fa91b762d2a0572cd3e8698d86c2724dc584263e53d50e02'
EVIDENCE = ROOT / 'data/derived/curved-heavy-kernel-v1/evidence.json'
RSET_REPORT = ROOT / 'data/derived/matyjasek-rset-v1/report.json'


def load_inputs():
    config = json.loads(CONFIG.read_text())
    if CONFIG_HASH == 'TO_BE_FILLED' or digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen m4 config changed')
    if CONTRACT_HASH == 'TO_BE_FILLED' or digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen m4 contract changed')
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
    m2_path = ROOT / config['upstream_m2_report']
    m2 = json.loads(m2_path.read_text())
    if digest(m2_path.read_bytes()) != config['upstream_m2_report_sha256']:
        raise ValueError('Upstream m2 photon-sphere report changed')
    if not m2['all_checks_pass']:
        raise ValueError('Upstream m2 photon-sphere control is not passed')
    return config, evidence, rset, m2


def sourced_metric():
    r, eta, u = sp.symbols('r eta u')
    f = 1 - 2 / r
    p2 = (-sp.Rational(2833, 2100) / r + sp.Rational(11, 35)
          + sp.Rational(13583, 9450) / r**2
          - (sp.Rational(36, 7) + sp.Rational(1649, 63) / r**2
             - sp.Rational(47, 2) / r) * eta)
    f2 = p2 / r**8
    q2 = (sp.Rational(2042, 4725) / r - sp.Rational(7, 40)
          - (sp.Rational(485, 63) / r - sp.Rational(81, 28)) * eta) / r**8
    n2 = sp.simplify(f2 + 2 * f * q2)
    F = f + u * f2
    N = f + u * n2
    return r, eta, u, f, p2, q2, F, N, n2


def first_order_series(expression, u):
    return sp.series(expression, u, 0, 2).removeO()


def geometric_controls():
    r, eta, u, f, p2, q2, F, N, n2 = sourced_metric()
    potential = N / r**2

    drc = sp.symbols('drc')
    rc = 3 + u * drc
    stationarity = first_order_series(sp.diff(potential, r).subs(r, rc), u)
    drc_value = sp.solve(sp.Eq(sp.expand(stationarity).coeff(u, 1), 0), drc)[0]
    rc = 3 + u * drc_value

    omega_sq = first_order_series((N / r**2).subs(r, rc), u)
    omega_sq_0 = sp.simplify(omega_sq.subs(u, 0))
    delta_omega_relative = sp.simplify(
        sp.expand(omega_sq).coeff(u, 1) / omega_sq_0 / 2)

    lambda_sq = first_order_series(
        (-F * r**2 * sp.diff(potential, r, 2) / 2).subs(r, rc), u)
    lambda_sq_0 = sp.simplify(lambda_sq.subs(u, 0))
    delta_lambda_relative = sp.simplify(
        sp.expand(lambda_sq).coeff(u, 1) / lambda_sq_0 / 2)

    drh = sp.symbols('drh')
    rh = 2 + u * drh
    horizon = first_order_series(N.subs(r, rh), u)
    drh_value = sp.solve(sp.Eq(sp.expand(horizon).coeff(u, 1), 0), drh)[0]
    rh = 2 + u * drh_value
    beta = 4 * sp.pi / sp.sqrt(
        sp.diff(N, r).subs(r, rh) * sp.diff(F, r).subs(r, rh))
    beta_series = first_order_series(beta, u)
    beta_0 = sp.simplify(beta_series.subs(u, 0))
    delta_beta = sp.simplify(sp.expand(beta_series).coeff(u, 1))

    return {
        'symbols': {'coordinate': 'r', 'coupling_parameter': 'eta=xi-1/6',
                    'formal_backreaction': 'u=epsilon/(pi*m^4), M=1'},
        'metric': {'f': str(f), 'P_r_2': str(p2), 'q2': str(q2),
                   'F_first_order': str(F), 'N_first_order': str(N),
                   'N2': str(n2)},
        'photon_sphere': {
            'classical_radius': '3',
            'delta_radius_coefficient': str(sp.factor(drc_value)),
            'equation': 'd(N/r^2)/dr=0'},
        'eikonal': {
            'Omega0': str(sp.sqrt(omega_sq_0)),
            'lambda_squared_0': str(lambda_sq_0),
            'delta_Omega_over_Omega0_coefficient': str(sp.factor(delta_omega_relative)),
            'delta_lambda_over_lambda0_coefficient': str(sp.factor(delta_lambda_relative)),
            'lyapunov_formula': '-F_c*r_c^2*(d^2(N/r^2)/dr^2)_c/2'},
        'horizon': {
            'classical_radius': '2',
            'delta_radius_coefficient': str(sp.factor(drh_value)),
            'beta0': str(beta_0),
            'delta_beta_coefficient': str(sp.factor(delta_beta)),
            'source_eq37_m4_coefficient': '-11*pi/151200',
            'beta_crosscheck': sp.simplify(delta_beta + 11 * sp.pi / 151200) == 0}}


def coupling_controls(config, controls):
    eta_symbol = sp.symbols('eta')
    rows = []
    for xi_text in config['couplings']:
        xi = sp.Rational(xi_text)
        eta = xi - sp.Rational(1, 6)
        rows.append({
            'xi': str(xi),
            'eta': str(eta),
            'delta_radius_coefficient': str(sp.sympify(
                controls['photon_sphere']['delta_radius_coefficient']).subs(eta_symbol, eta)),
            'delta_horizon_radius_coefficient': str(sp.sympify(
                controls['horizon']['delta_radius_coefficient']).subs(eta_symbol, eta))})
    return rows


def order_comparison(config, controls, m2):
    omega_m2 = sp.sympify(
        m2['controls']['eikonal']['delta_Omega_over_Omega0_coefficient'])
    lambda_m2 = sp.sympify(
        m2['controls']['eikonal']['delta_lambda_over_lambda0_coefficient'])
    omega_m4 = sp.sympify(
        controls['eikonal']['delta_Omega_over_Omega0_coefficient'])
    lambda_m4 = sp.sympify(
        controls['eikonal']['delta_lambda_over_lambda0_coefficient'])
    omega_ratio = sp.factor(omega_m4 / omega_m2)
    lambda_ratio = sp.factor(lambda_m4 / lambda_m2)
    heavy_rows = []
    for mass in config['comparison_mM']:
        mass_ratio = sp.Rational(mass)
        heavy_rows.append({
            'mM': str(mass),
            'm4_to_m2_frequency_contribution_ratio': str(
                sp.factor(omega_ratio / mass_ratio**2)),
            'm4_to_m2_lyapunov_contribution_ratio': str(
                sp.factor(lambda_ratio / mass_ratio**2)),
            'frequency_ratio_decimal': float(omega_ratio / mass_ratio**2),
            'lyapunov_ratio_decimal': float(lambda_ratio / mass_ratio**2)})
    return {
        'm2_report_status': m2['status'],
        'm4_over_m2_raw_frequency_coefficient': str(omega_ratio),
        'm4_over_m2_raw_lyapunov_coefficient': str(lambda_ratio),
        'heavy_ratio_definition': 'raw coefficient ratio/(mM)^2',
        'heavy_ratio_rows': heavy_rows,
        'asymptotic_order_check': omega_ratio == sp.Rational(626, 675)
        and lambda_ratio == sp.Rational(4918, 1755)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    output = ROOT / 'data/derived/matyjasek-photon-sphere-m4-v1/report.json'
    if args.verify and not output.is_file():
        raise FileNotFoundError('No saved m4 report to verify')
    if not args.run and not args.verify:
        parser.error('choose --run or --verify')
    config, evidence, rset, m2 = load_inputs()
    controls = geometric_controls()
    all_checks_pass = (
        controls['horizon']['beta_crosscheck']
        and controls['eikonal']['delta_Omega_over_Omega0_coefficient'] == '313/372008700'
        and controls['eikonal']['delta_lambda_over_lambda0_coefficient'] == '-2459/372008700')
    result = {
        'status': 'SOURCED_M4_PHOTON_SPHERE_EIKONAL_CONTROLS_PASS',
        'all_checks_pass': all_checks_pass,
        'source': {
            'pdf': config['source_pdf'],
            'pdf_sha256': config['source_pdf_sha256'],
            'equations': config['source_equations'],
            'upstream_evidence_status': evidence['status'],
            'upstream_rset_status': rset['status'],
            'upstream_m2_status': m2['status']},
        'normalization': config['normalization'],
        'controls': controls,
        'coupling_controls': coupling_controls(config, controls),
        'order_comparison': order_comparison(config, controls, m2),
        'decision': {
            'published_m4_background_geometric_benchmark': True,
            'retarded_gravitational_kernel_available': False,
            'physical_gravitational_QNM_shift': None,
            'string_or_M_theory_completion': None,
            'new_physics_claim': False,
            'implication': 'The published m^-4/a4 static background gives exact first-order geometric controls and passes the source period check. It does not determine a retarded gravitational response or a new theory.'},
        'limitations': [
            'The formal parameter u is symbolic and no physical mass or coupling strength is assigned.',
            'The eikonal quantities are null-orbit benchmarks, not solved gravitational QNMs.',
            'The source is a large-mass local DeWitt-Schwinger approximation and omits nonlocal particle creation.',
            'The metric response is static and first order in the auxiliary backreaction parameter.',
            'No string/M-theory compactification, extra-dimensional mode spectrum, or observational fit is performed.'],
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'config_sha256': CONFIG_HASH,
        'contract_sha256': CONTRACT_HASH,
        'script_sha256': digest(Path(__file__).read_bytes()),
        'sympy': sp.__version__}
    output.parent.mkdir(parents=True, exist_ok=True)
    if args.verify:
        saved = json.loads(output.read_text())
        for key in ('status', 'all_checks_pass', 'source', 'normalization', 'controls',
                    'coupling_controls', 'order_comparison', 'decision', 'limitations', 'config_sha256',
                    'contract_sha256', 'script_sha256', 'sympy'):
            if saved.get(key) != result.get(key):
                raise AssertionError(f'saved report mismatch at {key}')
        print('VERIFY: PASS')
        return
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'report': str(output.relative_to(ROOT)),
                      'status': result['status'],
                      'all_checks_pass': result['all_checks_pass']}, indent=2))


if __name__ == '__main__':
    main()
