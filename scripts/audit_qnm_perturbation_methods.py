#!/usr/bin/env python3
"""Audit whether pinned QNM methods close the current gravitational branch."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess

from geometry_bridge_benchmark import ROOT, digest

CONFIG = ROOT / 'config/discovery_qnm_method_gate_v1.json'
CONTRACT = ROOT / 'docs/qnm_perturbation_method_gate_20260927.md'
OUTPUT = ROOT / 'data/derived/qnm-method-gate-v1/report.json'
CONFIG_HASH = '2bc003edbb57abdc67a0443a8c8ed92ff89672e3a0991f2499af1b14eca8c5dd'
CONTRACT_HASH = '7a7b3c6e7eb3f9dc6e6e89d3782e1d5111a2818df0ac7f9ac9f65146fdb7b905'


def nested_get(value, path):
    for part in path.split('.'):
        value = value[part]
    return value


def load_inputs():
    config = json.loads(CONFIG.read_text())
    if CONFIG_HASH == 'TO_BE_FILLED' or digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen QNM-method config changed')
    if CONTRACT_HASH == 'TO_BE_FILLED' or digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen QNM-method contract changed')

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
        path = ROOT / item['path']
        payload = json.loads(path.read_text())
        checks = []
        for key, expected in item['checks'].items():
            actual = nested_get(payload, key)
            checks.append({'path': key, 'expected': expected, 'actual': actual,
                           'passed': actual == expected})
        if not all(row['passed'] for row in checks):
            raise ValueError(f"Local gate input mismatch: {item['path']}")
        local_inputs.append({'path': item['path'], 'checks': checks})
    return config, sources, local_inputs


def build_result(config, sources, local_inputs):
    source_checks = all(all(row['found'] for row in source['markers'])
                        for source in sources)
    local_checks = all(all(row['passed'] for row in item['checks'])
                       for item in local_inputs)
    return {
        'status': 'QNM_METHOD_GATE_COMPLETE',
        'all_checks_pass': source_checks and local_checks,
        'sources': sources,
        'method_transfer': {
            'perturbative_master_equation_framework_available': True,
            'inhomogeneous_order_by_order_QNM_equations_available': True,
            'tortoise_coordinate_expansion_required_when_metric_deforms': True,
            'analytic_contour_regularization_for_divergent_QNM_bilinear_available': True,
            'regularization_source_system': 'Kerr Teukolsky conserved-current bilinear',
            'Schwarzschild_current_branch_bilinear_implemented': False,
            'current_branch_gravitational_master_equation_implemented': False,
        },
        'local_gate_inputs': local_inputs,
        'decision': {
            'static_heavy_field_background_available': True,
            'retarded_finite_mass_stress_kernel_available': False,
            'gravitational_master_equation_for_current_metric_available': False,
            'regularized_current_branch_QNM_bilinear_available': False,
            'physical_gravitational_QNM_shift': None,
            'new_physics_claim': False,
            'implication': (
                'The pinned methods define a credible route in principle, but the '
                'current branch still lacks the causal metric response, a derived '
                'gravitational master equation and a Schwarzschild-appropriate '
                'regularized bilinear or direct boundary solver. No physical QNM '
                'shift is computed.'
            )
        },
        'limitations': [
            'Hatsuda-Kimura is a general perturbative framework, not a supplied current-branch potential.',
            'Green et al. construct a finite Kerr Teukolsky bilinear; transfer to Schwarzschild Regge-Wheeler/Zerilli variables requires a derivation.',
            'The saved scalar WKB branch is a test-field control and cannot stand in for metric perturbations.',
            'A static renormalized stress tensor is not a retarded susceptibility or state-dependent response.',
            'No QNM solve, observational inference or new-physics claim was run.'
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
        for key in ('status', 'all_checks_pass', 'sources', 'method_transfer',
                    'local_gate_inputs', 'decision', 'limitations',
                    'config_sha256', 'contract_sha256', 'script_sha256'):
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
