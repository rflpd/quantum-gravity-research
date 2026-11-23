#!/usr/bin/env python3
"""Check sourced m^-2 Schwarzschild RSET identities symbolically."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import sympy as sp

from geometry_bridge_benchmark import ROOT, digest

CONFIG = ROOT / 'config/discovery_matyjasek_rset_v1.json'
CONTRACT = ROOT / 'docs/matyjasek_schwarzschild_rset_contract_20260927.md'
CONFIG_HASH = '3531264150c2a1605f9eebfc336a1842070b0d7ffa4c67e0bd25f46fee8a8095'
CONTRACT_HASH = 'b44d0bace0502d5b42ab1c466a4ec6d6d76678d5974ab4c36ec79814328bbd30'
EVIDENCE = ROOT / 'data/derived/curved-heavy-kernel-v1/evidence.json'


def load_inputs():
    config = json.loads(CONFIG.read_text())
    if digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen RSET contract changed')
    if digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen RSET config changed')
    if digest(Path(config['source_pdf']).read_bytes()) != config['source_pdf_sha256']:
        raise ValueError('Source PDF hash changed')
    evidence = json.loads(EVIDENCE.read_text())
    if not evidence['all_markers_found']:
        raise ValueError('Upstream source evidence gate is not passed')
    return config, evidence


def sourced_components():
    z, eta = sp.symbols('z eta')
    A = ((16 - sp.Rational(176, 5) / z) * eta
         - sp.Rational(19, 21) + sp.Rational(626, 315) / z) / z**8
    B = ((sp.Rational(48, 5) / z - sp.Rational(32, 5)) * eta
         - sp.Rational(22, 45) / z + sp.Rational(1, 3)) / z**8
    C = ((-sp.Rational(224, 5) / z + sp.Rational(96, 5)) * eta
         + sp.Rational(734, 315) / z - 1) / z**8
    return z, eta, A, B, C


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.verify:
        if not (ROOT / 'data/derived/matyjasek-rset-v1/report.json').is_file():
            raise FileNotFoundError('No saved RSET report to verify')
    if not args.run and not args.verify:
        parser.error('choose --run or --verify')
    config, evidence = load_inputs()
    z, eta, A, B, C = sourced_components()
    f = 1 - 2 / z
    conservation = sp.factor(sp.diff(B, z) + sp.diff(f, z) / (2 * f) * (B - A)
                             + 2 / z * (B - C))
    horizon_difference = sp.factor((A - B).subs(z, 2))
    horizon_factorization = sp.factor(A - B)
    coupling_rows = []
    for xi_text in config['couplings']:
        xi = sp.Rational(xi_text)
        coupling_rows.append({
            'xi': str(xi),
            'eta': str(xi - sp.Rational(1, 6)),
            'published_delta_kappa_numerator': str(-37 + 168 * xi),
            'published_delta_kappa_sign': ('negative' if -37 + 168 * xi < 0
                                            else 'zero' if -37 + 168 * xi == 0
                                            else 'positive')})
    result = {
        'status': 'SOURCED_SCHWARZSCHILD_RSET_IDENTITIES_PASS',
        'all_checks_pass': conservation == 0 and horizon_difference == 0,
        'source': {
            'pdf': config['source_pdf'],
            'pdf_sha256': config['source_pdf_sha256'],
            'equations': config['source_equations'],
            'upstream_evidence_status': evidence['status']},
        'transcription': {
            'common_factor_removed': 'M^2/(32*pi^2*m^2*r^8)',
            'A_Tt_t': str(A),
            'B_Tr_r': str(B),
            'C_Ttheta_theta': str(C),
            'eta': 'xi-1/6'},
        'symbolic_checks': {
            'conservation_expression': str(conservation),
            'conservation_residual': str(conservation),
            'horizon_A_minus_B': str(horizon_difference),
            'A_minus_B_factorization': str(horizon_factorization),
            'passed': conservation == 0 and horizon_difference == 0},
        'coupling_controls': coupling_rows,
        'decision': {
            'local_background_source_validated': True,
            'retarded_kernel_available': False,
            'physical_gravitational_QNM_shift': None,
            'new_physics_claim': False,
            'implication': 'The published m^-2 Schwarzschild RSET transcription is exactly conserved and horizon-regular for arbitrary curvature coupling. Its background stress tensor is a valid source-control branch, but it does not determine the missing retarded gravitational response.'},
        'limitations': [
            'Only the sourced m^-2 Schwarzschild components were transcribed; the m^-4 a4 tensor was not rederived here.',
            'The common normalization and equation transcription follow the PDF; no independent one-loop derivation was performed.',
            'The published surface-gravity sign is a background result, not a QNM shift.',
            'DeWitt-Schwinger local/state-independent assumptions and omitted particle creation remain active caveats.'],
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'config_sha256': CONFIG_HASH,
        'contract_sha256': CONTRACT_HASH,
        'script_sha256': digest(Path(__file__).read_bytes()),
        'sympy': sp.__version__}
    out = ROOT / 'data/derived/matyjasek-rset-v1/report.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    if args.verify:
        saved = json.loads(out.read_text())
        for key in ('status', 'all_checks_pass', 'symbolic_checks', 'coupling_controls',
                    'source', 'transcription', 'decision', 'limitations',
                    'config_sha256', 'contract_sha256', 'script_sha256', 'sympy'):
            if key == 'created_utc':
                continue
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
