#!/usr/bin/env python3
"""Audit the printed coordinate and QNM-inner-product boundaries of prior art."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess

import mpmath as mp

from geometry_bridge_benchmark import ROOT, digest

CONFIG = ROOT / 'config/discovery_semiclassical_qnm_prior_v1.json'
PDF = ROOT / 'data/raw/physics-bridge-references/semiclassical-qnm-prior-v1/haddad_semiclassical_qnm_2026-02-02.pdf'
RECEIPT = ROOT / 'data/raw/physics-bridge-references/semiclassical-qnm-prior-v1/haddad_semiclassical_qnm_2026-02-02.pdf.receipt.json'
CONTRACT = ROOT / 'docs/semiclassical_qnm_prior_audit_20260927.md'
CONFIG_HASH = '385dc0793019187683ab73e2d6140991d2a4c55f2bb839fdb48516abda271908'
CONTRACT_HASH = '239c7b3c52bc3e7238142bf2c0ce0dac042ce7cc182ea2750b260aad21bd737b'


def load_inputs():
    config = json.loads(CONFIG.read_text())
    if CONFIG_HASH == 'TO_BE_FILLED' or digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen prior-audit config changed')
    if CONTRACT_HASH == 'TO_BE_FILLED' or digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen prior-audit contract changed')
    receipt = json.loads(RECEIPT.read_text())
    if digest(PDF.read_bytes()) != config['source_pdf_sha256']:
        raise ValueError('Prior-art PDF hash changed')
    if receipt['sha256'] != config['source_pdf_sha256'] or receipt['bytes'] != PDF.stat().st_size:
        raise ValueError('Prior-art receipt mismatch')
    text = subprocess.run(['pdftotext', '-layout', str(PDF), '-'],
                          check=True, capture_output=True, text=True).stdout
    normalized = ' '.join(text.replace('\u2212', '-').split())
    marker_rows = [{'marker': marker, 'found': marker in normalized}
                   for marker in config['markers']]
    if not all(row['found'] for row in marker_rows):
        raise ValueError('Declared source marker missing')
    return config, receipt, text, marker_rows


def coordinate_audit(config):
    mp.mp.dps = 60
    w = 2 * mp.mpc('0.37367', '-0.08896')
    rows = []
    ell = config['settings']['ell']
    for x in (mp.mpf(str(value)) for value in config['settings']['x']):
        f = 1 - 1 / x
        a = (1 / x * (1 + 1 / x + 1 / x**2)
             + 3 * mp.log(1 - 1 / x))
        b = (1 / x * (1 - 1 / x - 1 / x**2)
             - 3 * mp.log(1 - 1 / x))
        s = (b - a) / 2
        a_fn = lambda z: (1 / z * (1 + 1 / z + 1 / z**2)
                          + 3 * mp.log(1 - 1 / z))
        b_fn = lambda z: (1 / z * (1 - 1 / z - 1 / z**2)
                          - 3 * mp.log(1 - 1 / z))
        s_fn = lambda z: (b_fn(z) - a_fn(z)) / 2
        s_second_tortoise = f * mp.diff(lambda z: (1 - 1 / z) * mp.diff(s_fn, z), x)
        V0 = f * (ell * (ell + 1) / x**2 - 3 / x**3)
        ab_fn = lambda z: a_fn(z) - b_fn(z)
        Vsc = f * (a * (ell * (ell + 1) / x**2 - 3 / x**3)
                   + ell * (ell + 1) / x**2 * x * mp.diff(ab_fn, x))
        equation_term = 2 * s * (w**2 - V0) + s_second_tortoise / 2
        rows.append({
            'x_r_over_rH': str(x),
            'a1_common_factor_stripped': mp.nstr(a, 30),
            'b1_common_factor_stripped': mp.nstr(b, 30),
            's_common_factor_stripped': mp.nstr(s, 30),
            'Vsc_common_factor_stripped': mp.nstr(Vsc, 30),
            'coordinate_equation_term_real': mp.nstr(mp.re(equation_term), 30),
            'coordinate_equation_term_imag': mp.nstr(mp.im(equation_term), 30),
            'abs_coordinate_term_over_abs_Vsc': mp.nstr(abs(equation_term) / abs(Vsc), 30)})
    return {
        'printed_dimensionless_frequency_rH_omega': '0.74734-0.17792i',
        'physical_tortoise_factor_s': '(b1-a1)/2',
        'equation_level_term': '2*s*(omega^2-V0)+(1/2)*d2s/drstar0^2',
        'rows': rows,
        'nonzero_at_all_settings': all(abs(mp.mpf(row['abs_coordinate_term_over_abs_Vsc'])) > 0
                                       for row in rows)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    output = ROOT / 'data/derived/semiclassical-qnm-prior-v1/report.json'
    if args.verify and not output.is_file():
        raise FileNotFoundError('No prior-art report to verify')
    if not args.run and not args.verify:
        parser.error('choose --run or --verify')
    config, receipt, text, marker_rows = load_inputs()
    del text
    coordinate = coordinate_audit(config)
    result = {
        'status': 'PRIOR_ART_QNM_BOUNDARY_AUDIT_COMPLETE',
        'all_checks_pass': coordinate['nonzero_at_all_settings'] and all(
            row['found'] for row in marker_rows),
        'source': {
            'pdf': str(PDF.relative_to(ROOT)),
            'pdf_sha256': config['source_pdf_sha256'],
            'bytes': receipt['bytes'],
            'doi': receipt['doi'],
            'peer_review_status_in_source': receipt['peer_review_status_in_source'],
            'markers': marker_rows},
        'coordinate_audit': coordinate,
        'qnm_bilinear_audit': {
            'printed_frequency_has_negative_imaginary_part': True,
            'real_axis_outgoing_ingoing_modes_exponentially_grow': True,
            'printed_formula_uses_complex_conjugate_and_abs_squared': True,
            'finite_grid_cutoff_printed_in_source': '[-500*rH,+500*rH]',
            'explicit_regularized_bilinear_specified': False,
            'code_public_in_source': 'to be made public upon acceptance',
            'closed': False},
        'branch_comparison': {
            'source_field_state': 'massless conformally coupled scalar in Hartle-Hawking state',
            'current_branch': 'massive local DeWitt-Schwinger m^-2/m^-4 Schwarzschild source',
            'same_source_branch': False},
        'decision': {
            'source_prior_art_present': True,
            'full_retarded_kernel_for_current_branch': False,
            'coordinate_consistency_closed': False,
            'QNM_bilinear_regularization_closed': False,
            'current_branch_validated_by_prior_art': False,
            'physical_gravitational_QNM_shift': None,
            'new_physics_claim': False,
            'implication': 'The manuscript is relevant prior art but does not close the coordinate/master-variable or QNM-bilinear gates needed to import its coefficient into the current branch.'},
        'limitations': [
            'The coordinate term is a conditional consistency audit of the printed equations, not a claim that no alternative master-variable derivation can absorb it.',
            'The source is a preprint and its custom analysis code was not available.',
            'No observational posterior, event data or reported coefficient was reused as a current-branch prediction.',
            'The current massive-field source and the manuscript Hartle-Hawking massless source are physically different branches.'],
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'config_sha256': CONFIG_HASH,
        'contract_sha256': CONTRACT_HASH,
        'script_sha256': digest(Path(__file__).read_bytes()),
        'mpmath': mp.__version__}
    output.parent.mkdir(parents=True, exist_ok=True)
    if args.verify:
        saved = json.loads(output.read_text())
        for key in ('status', 'all_checks_pass', 'source', 'coordinate_audit',
                    'qnm_bilinear_audit', 'branch_comparison', 'decision',
                    'limitations', 'config_sha256', 'contract_sha256',
                    'script_sha256', 'mpmath'):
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
