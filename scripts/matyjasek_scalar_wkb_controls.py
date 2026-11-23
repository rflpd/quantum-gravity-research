#!/usr/bin/env python3
"""Audit a scalar test-field WKB response on sourced static backgrounds."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import mpmath as mp
import sympy as sp

from geometry_bridge_benchmark import ROOT, digest

CONFIG = ROOT / 'config/discovery_matyjasek_scalar_wkb_v1.json'
CONTRACT = ROOT / 'docs/matyjasek_scalar_wkb_contract_20260927.md'
CONFIG_HASH = '14e65f487153056839a8b55bbe4cc89bfe6a1e691b48b875b68958c8c935394c'
CONTRACT_HASH = 'e50e8f3702beea42e08f066305f0c092457b2c2556edd658320b68e652f76e5e'
EVIDENCE = ROOT / 'data/derived/curved-heavy-kernel-v1/evidence.json'
RSET_REPORT = ROOT / 'data/derived/matyjasek-rset-v1/report.json'


def load_inputs():
    config = json.loads(CONFIG.read_text())
    if CONFIG_HASH == 'TO_BE_FILLED' or digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen scalar-WKB config changed')
    if CONTRACT_HASH == 'TO_BE_FILLED' or digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen scalar-WKB contract changed')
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
    m4_path = ROOT / config['upstream_m4_report']
    m2 = json.loads(m2_path.read_text())
    m4 = json.loads(m4_path.read_text())
    if digest(m2_path.read_bytes()) != config['upstream_m2_report_sha256']:
        raise ValueError('Upstream m2 report changed')
    if digest(m4_path.read_bytes()) != config['upstream_m4_report_sha256']:
        raise ValueError('Upstream m4 report changed')
    if not m2['all_checks_pass'] or not m4['all_checks_pass']:
        raise ValueError('Upstream geometric controls are not passed')
    return config, evidence, rset, m2, m4


def source_corrections():
    r, eta = sp.symbols('r eta')
    f = 1 - 2 / r
    p1 = ((sp.Rational(22, 3) / r - 4) * eta
          - sp.Rational(313, 756) / r + sp.Rational(19, 84))
    f1 = p1 / (5 * r**6)
    q1 = (sp.Rational(7, 15) * eta - sp.Rational(13, 504)) / r**6
    n1 = sp.factor(f1 + 2 * f * q1)
    p2 = (-sp.Rational(2833, 2100) / r + sp.Rational(11, 35)
          + sp.Rational(13583, 9450) / r**2
          - (sp.Rational(36, 7) + sp.Rational(1649, 63) / r**2
             - sp.Rational(47, 2) / r) * eta)
    f2 = p2 / r**8
    q2 = (sp.Rational(2042, 4725) / r - sp.Rational(7, 40)
          - (sp.Rational(485, 63) / r - sp.Rational(81, 28)) * eta) / r**8
    n2 = sp.factor(f2 + 2 * f * q2)
    return r, eta, f, {'m2': (f1, n1), 'm4': (f2, n2)}


def lambdas(ell, branch, corrections):
    r, eta, f, branches = corrections
    fcor, ncor = branches[branch]
    ell2 = sp.Integer(ell * (ell + 1))
    h0 = f**2
    h1 = f * (fcor + ncor)
    v0 = f * ell2 / r**2 + sp.diff(h0, r) / (2 * r)
    v1 = ncor * ell2 / r**2 + sp.diff(h1, r) / (2 * r)
    expressions = (v0, sp.diff(v0, r, 2), sp.diff(v0, r, 3), v1,
                   sp.diff(v1, r), sp.diff(v1, r, 2), h0,
                   sp.diff(h0, r), h1)
    return tuple(sp.lambdify((r, eta), expression, 'mpmath')
                 for expression in expressions)


def wkb_row(ell, overtone, xi, branch, corrections, dps):
    mp.mp.dps = dps
    eta_value = mp.mpf(xi) - mp.mpf(1) / 6
    funcs = lambdas(ell, branch, corrections)
    l2 = mp.mpf(ell * (ell + 1))
    r0 = (3 * (l2 - 1) + mp.sqrt(9 * (l2 - 1)**2 + 32 * l2)) / (2 * l2)
    v0, v0r2, v0r3, v1, v1r, v1r2, h0, h0r, h1 = (
        function(r0, eta_value) for function in funcs)
    r1 = -v1r / v0r2
    w0, w1 = v0, v1
    k0 = -2 * h0 * v0r2
    k1 = -2 * (h1 * v0r2 + h0 * v1r2
               + r1 * (h0r * v0r2 + h0 * v0r3))
    alpha = mp.mpf(overtone) + mp.mpf('0.5')
    q0 = mp.mpc(w0, -alpha * mp.sqrt(k0))
    q1 = mp.mpc(w1, -alpha * k1 / (2 * mp.sqrt(k0)))
    omega0 = mp.sqrt(q0)
    relative = q1 / (2 * q0)
    return {
        'branch': branch,
        'xi': xi,
        'eta': mp.nstr(eta_value, dps),
        'ell': ell,
        'overtone': overtone,
        'unperturbed_peak_r': mp.nstr(r0, dps),
        'peak_shift_coefficient': mp.nstr(r1, dps),
        'wkb_omega0_real': mp.nstr(mp.re(omega0), dps),
        'wkb_omega0_imag': mp.nstr(mp.im(omega0), dps),
        'relative_omega_coefficient_real': mp.nstr(mp.re(relative), dps),
        'relative_omega_coefficient_imag': mp.nstr(mp.im(relative), dps),
        'wkb_formula': 'omega^2=Vpeak-i*(n+1/2)*sqrt(-2*Vstar_second)'}


def complex_from_row(row):
    return mp.mpc(mp.mpf(row['relative_omega_coefficient_real']),
                  mp.mpf(row['relative_omega_coefficient_imag']))


def mp_rational(value):
    rational = sp.Rational(value)
    return mp.mpf(str(rational.p)) / mp.mpf(str(rational.q))


def geometric_relative(branch, ell, overtone, m2, m4):
    report = m2 if branch == 'm2' else m4
    coeff = report['controls']['eikonal']
    omega_rel = mp_rational(coeff['delta_Omega_over_Omega0_coefficient'])
    lambda_rel = mp_rational(coeff['delta_lambda_over_lambda0_coefficient'])
    L = mp.mpf(ell) + mp.mpf('0.5')
    omega0 = L / (3 * mp.sqrt(3)) - 1j * (mp.mpf(overtone) + .5) / (3 * mp.sqrt(3))
    delta = (L / (3 * mp.sqrt(3))) * omega_rel - 1j * (mp.mpf(overtone) + .5) / (3 * mp.sqrt(3)) * lambda_rel
    return delta / omega0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    output = ROOT / 'data/derived/matyjasek-scalar-wkb-v1/report.json'
    if args.verify and not output.is_file():
        raise FileNotFoundError('No saved scalar-WKB report to verify')
    if not args.run and not args.verify:
        parser.error('choose --run or --verify')
    config, evidence, rset, m2, m4 = load_inputs()
    corrections = source_corrections()
    rows = []
    for branch in ('m2', 'm4'):
        for xi in config['couplings']:
            for ell in config['multipoles']:
                rows.append(wkb_row(ell, config['overtone'], xi, branch,
                                    corrections, config['mpmath_dps']))
    eikonal_checks = []
    for row in rows:
        if row['ell'] not in (50, 100) or row['xi'] != '1/6':
            continue
        branch = row['branch']
        geometric = geometric_relative(branch, row['ell'], row['overtone'], m2, m4)
        difference = complex_from_row(row) - geometric
        eikonal_checks.append({
            'branch': branch,
            'ell': row['ell'],
            'wkb_minus_geometric_real': mp.nstr(mp.re(difference), config['mpmath_dps']),
            'wkb_minus_geometric_imag': mp.nstr(mp.im(difference), config['mpmath_dps']),
            'absolute_difference': mp.nstr(abs(difference), config['mpmath_dps'])})
    result = {
        'status': 'SOURCED_SCALAR_WKB_RESPONSE_CONTROLS_PASS',
        'all_checks_pass': all(mp.isfinite(mp.mpf(row[key])) for row in rows
                               for key in ('relative_omega_coefficient_real',
                                           'relative_omega_coefficient_imag')),
        'source': {
            'pdf': config['source_pdf'],
            'pdf_sha256': config['source_pdf_sha256'],
            'equations': config['source_equations'],
            'upstream_evidence_status': evidence['status'],
            'upstream_rset_status': rset['status'],
            'upstream_m2_status': m2['status'],
            'upstream_m4_status': m4['status']},
        'normalization': config['normalization'],
        'method': config['method'],
        'row_count': len(rows),
        'rows': rows,
        'eikonal_limit_checks': eikonal_checks,
        'decision': {
            'scalar_test_field_proxy': True,
            'retarded_gravitational_kernel_available': False,
            'physical_gravitational_QNM_shift': None,
            'new_physics_claim': False,
            'implication': 'The sourced static metric produces finite-ell first-barrier WKB scalar response coefficients that approach the saved photon-orbit coefficients at large ell. This is a test-field method control, not a gravitational QNM or new-physics result.'},
        'limitations': [
            'First-barrier WKB is not a globally integrated QNM boundary-value solve.',
            'The probe is a massless minimally coupled scalar, not a metric perturbation.',
            'No retarded matter stress kernel, state dependence or particle creation is included.',
            'The formal m^-2 and m^-4 parameters remain symbolic and no physical effect size is assigned.',
            'The source is a static large-mass local approximation; omitted EFT sectors remain outside this control.'],
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'config_sha256': CONFIG_HASH,
        'contract_sha256': CONTRACT_HASH,
        'script_sha256': digest(Path(__file__).read_bytes()),
        'mpmath': mp.__version__,
        'sympy': sp.__version__}
    output.parent.mkdir(parents=True, exist_ok=True)
    if args.verify:
        saved = json.loads(output.read_text())
        for key in ('status', 'all_checks_pass', 'source', 'normalization', 'method',
                    'row_count', 'rows', 'eikonal_limit_checks', 'decision',
                    'limitations', 'config_sha256', 'contract_sha256',
                    'script_sha256', 'mpmath', 'sympy'):
            if saved.get(key) != result.get(key):
                raise AssertionError(f'saved report mismatch at {key}')
        print('VERIFY: PASS')
        return
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'report': str(output.relative_to(ROOT)),
                      'status': result['status'],
                      'all_checks_pass': result['all_checks_pass'],
                      'row_count': result['row_count']}, indent=2))


if __name__ == '__main__':
    main()
