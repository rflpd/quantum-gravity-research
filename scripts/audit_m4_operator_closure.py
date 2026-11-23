#!/usr/bin/env python3
"""Audit the source and applicability boundary for the heavy-field m^-4 QNM route."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction
import json
from pathlib import Path
import subprocess

from geometry_bridge_benchmark import ROOT, digest

CONFIG = ROOT / 'config/discovery_m4_operator_closure_v1.json'
CONTRACT = ROOT / 'docs/m4_operator_closure_gate_20260927.md'
OUTPUT = ROOT / 'data/derived/m4-operator-closure-v1/report.json'
CONFIG_HASH = '0342c025e0541a4b1c3c5d497432a4a6672b3e6ee3275370e0e24b99687d76c4'
CONTRACT_HASH = '5f5b9ea95b820bda2b23bd6c100901b20cebed0692e102a36317814721b3a1c5'


def nested_get(value, path):
    for part in path.split('.'):
        value = value[part]
    return value


def read_local_input(item):
    payload = (ROOT / item['path']).read_bytes()
    if digest(payload) != item['sha256']:
        raise ValueError(f"Local input hash changed: {item['path']}")
    return json.loads(payload)


def load_inputs():
    config = json.loads(CONFIG.read_text())
    if CONFIG_HASH == 'TO_BE_FILLED' or digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen m4-closure config changed')
    if CONTRACT_HASH == 'TO_BE_FILLED' or digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen m4-closure contract changed')

    sources = []
    for source in config['sources']:
        pdf = ROOT / source['pdf']
        receipt_path = ROOT / source['receipt']
        receipt = json.loads(receipt_path.read_text())
        if digest(pdf.read_bytes()) != source['sha256']:
            raise ValueError(f"Source hash changed: {source['id']}")
        if receipt['sha256'] != source['sha256'] or receipt['bytes'] != pdf.stat().st_size:
            raise ValueError(f"Source receipt mismatch: {source['id']}")
        text = subprocess.run(['pdftotext', '-layout', str(pdf), '-'],
                              check=True, capture_output=True, text=True).stdout
        normalized = ' '.join(text.replace('\u2212', '-').split())
        markers = [{'marker': marker, 'found': marker in normalized}
                   for marker in source['markers']]
        if not all(row['found'] for row in markers):
            raise ValueError(f"Declared source marker missing: {source['id']}")
        sources.append({
            'id': source['id'],
            'title': source['title'],
            'arxiv_version': source['arxiv_version'],
            'pdf': source['pdf'],
            'pdf_sha256': source['sha256'],
            'bytes': receipt['bytes'],
            'markers': markers,
        })

    local_inputs = []
    for item in config['local_gate_inputs']:
        payload = read_local_input(item)
        checks = []
        for key, expected in item['checks'].items():
            actual = nested_get(payload, key)
            checks.append({'path': key, 'expected': expected, 'actual': actual,
                           'passed': actual == expected})
        if not all(row['passed'] for row in checks):
            raise ValueError(f"Local gate input mismatch: {item['path']}")
        local_inputs.append({'path': item['path'], 'sha256': item['sha256'], 'checks': checks})
    return config, sources, local_inputs


def a3_crosscheck():
    # Avramidi Table 1, reduced on a Ricci-flat 4D vacuum with I10=I9/2.
    c9 = Fraction(17, 7560)
    c10 = Fraction(-1, 270)
    reduced = c9 + c10 / 2
    normalized = reduced / 192
    reference = Fraction(1, 483840)
    return {
        'avramidi_c9': str(c9),
        'avramidi_c10': str(c10),
        'ricci_flat_reduced_c9_plus_c10_over_2': str(reduced),
        'normalized_real_scalar_cubic_coefficient': str(normalized),
        'retained_matching_coefficient': str(reference),
        'passed': normalized == reference,
    }


def build_result(config, sources, local_inputs):
    crosscheck = a3_crosscheck()
    return {
        'status': 'M4_OPERATOR_CLOSURE_GATE_COMPLETE',
        'all_checks_pass': all(all(row['found'] for row in source['markers'])
                               for source in sources) and all(
                                   all(row['passed'] for row in item['checks'])
                                   for item in local_inputs) and crosscheck['passed'],
        'sources': sources,
        'local_gate_inputs': local_inputs,
        'a3_independent_crosscheck': crosscheck,
        'closure': {
            'local_m4_functional_definition_evidence_available': True,
            'displayed_schwarzschild_m4_stress_specialization_available': True,
            'covariant_a4_derivation_algorithm_available': True,
            'independent_a3_coefficient_crosscheck_passed': crosscheck['passed'],
            'ricci_flat_scalar_a4_structure_inventory_available': True,
            'ricci_flat_scalar_a4_compact_term_count': 9,
            'string_inspired_scalar_gauge_minimal_basis_available': True,
            'string_based_on_shell_graviton_amplitude_route_available': True,
            'string_sources_directly_close_heavy_scalar_curved_a4': False,
            'canonical_scalar_loop_R4_coefficients_available': True,
            'leading_plane_wave_R4_phase_match_saved_report_verified': True,
            'upstream_arithmetic_rerun_by_this_audit': False,
            'heat_kernel_a4_to_canonical_R4_match_available': False,
            'canonical_quartic_weyl_operator_map_available': False,
            'linearized_axial_metric_hessian_available': False,
            'causal_state_dependent_response_available': False,
            'physical_m4_gravitational_QNM_shift': None,
        },
        'decision': {
            'continue_current_model': True,
            'static_m4_control_is_sufficient_for_QNM': False,
            'importing_cano_quartic_coefficients_without_matching_is_valid': False,
            'string_inspired_amplitude_matching_is_a_complete_off_shell_map': False,
            'using_on_shell_R4_coefficients_as_the_full_a4_functional_is_valid': False,
            'new_physics_claim': False,
            'implication': (
                'The local m^-4 action definition and an independent quartic-QNM '
                'method source are available, and an independent index-free source '
                'lists nine compact Ricci-flat scalar a4 structures. String-inspired '
                'sources add a minimal-basis route for scalar/gauge backgrounds and '
                'an on-shell four-graviton amplitude route, but neither directly '
                'closes the heavy-scalar curved a4 functional. Their reduction '
                'to the canonical operator map and linearized metric response is not '
                'yet done. The repository does contain a hash-verified saved leading-plane-wave '
                'R4 phase match with the scalar coefficients 11/9676800 and '
                '1/9676800 in its declared normalization; this is on-shell/principal '
                'data, not the full a4 functional. Continue by deriving the '
                'heat-kernel-to-R4 map or by extending the amplitude match with '
                'explicit off-shell/contact controls; '
                'do not report a physical m^-4 gravitational QNM shift yet.'
            )
        },
        'limitations': [
            'The displayed Schwarzschild stress tensor is a specialization of a functional, not its full perturbation Hessian.',
            'Published canonical scalar-loop quartic coefficients are available; the complete heat-kernel reduction and black-hole perturbation matching remain unfinished.',
            'This audit checks saved upstream bytes and selected fields, not a fresh upstream arithmetic replay or independent physical validation.',
            'The local DeWitt-Schwinger expansion omits nonlocal state-dependent particle creation.',
            'No new QNM solve, observational inference or new-physics claim was run.'
        ],
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'config_sha256': digest(CONFIG.read_bytes()),
        'contract_sha256': digest(CONTRACT.read_bytes()),
        'script_sha256': digest(Path(__file__).read_bytes()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.run == args.verify:
        parser.error('choose exactly one of --run or --verify')
    config, sources, local_inputs = load_inputs()
    result = build_result(config, sources, local_inputs)
    if args.verify:
        saved = json.loads(OUTPUT.read_text())
        for key in ('status', 'all_checks_pass', 'sources', 'local_gate_inputs',
                    'a3_independent_crosscheck', 'closure', 'decision', 'limitations', 'config_sha256',
                    'contract_sha256', 'script_sha256'):
            if saved.get(key) != result.get(key):
                raise AssertionError(f'saved report mismatch at {key}')
        print('VERIFY: PASS')
        return
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'report': str(OUTPUT.relative_to(ROOT)),
                      'status': result['status'],
                      'all_checks_pass': result['all_checks_pass']}, indent=2))


if __name__ == '__main__':
    main()
