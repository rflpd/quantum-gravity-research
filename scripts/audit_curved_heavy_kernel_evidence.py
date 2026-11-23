#!/usr/bin/env python3
"""Audit local primary PDFs for the curved heavy-field evidence boundary."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess

from geometry_bridge_benchmark import ROOT, digest

CONFIG = ROOT / 'config/discovery_curved_heavy_kernel_v1.json'
CONTRACT = ROOT / 'docs/curved_heavy_kernel_contract_20260927.md'
CONFIG_HASH = '7ac98fddfbb463e8a8f077519958e47b93e1a8b9715b74acf9cf2343cf5442b8'
CONTRACT_HASH = '55b67358b37d84e6865495ef608102142a4d31ad10ec6a962b3dee2f5e200e68'
RAW = ROOT / 'data/raw/physics-bridge-references/curved-heavy-kernel-v1'
OUTPUT = ROOT / 'data/derived/curved-heavy-kernel-v1/evidence.json'

MARKERS = {
    'matyjasek_tryniecki_0901.2746v1.pdf': {
        'local_large_mass': 'Compton length',
        'a3_sector': 'a3',
        'a4_sector': 'a4',
        'functional_variation': 'functional derivatives',
        'background_backreaction': 'back reaction',
        'nonlocal_omission': 'particle creation which is a nonlocal effect',
    },
    'belokogne_folacci_1404.7422v3.pdf': {
        'local_large_mass': 'large mass limit',
        'rset': 'renormalized stress-energy tensors',
        'state_omission': 'not take into account the quantum state',
        'qnm_as_future_use': 'quasinormal modes',
        'a3_sector': 'Gilkey-DeWitt coefficient a3',
    },
    'taylor_hiscock_anderson_gr-qc_9911119v1.pdf': {
        'static_semiclassical_equations': 'semiclassical Einstein equations',
        'local_ds': 'state-independent and entirely local',
        'large_mass_domain': 'Mm',
        'thermal_suppression': 'substantially less than the mass',
        'linear_backreaction': 'linearized semiclassical backreaction equations',
    },
}


def extract_text(pdf):
    result = subprocess.run(['pdftotext', '-layout', str(pdf), '-'],
                            check=True, capture_output=True, text=True)
    return result.stdout


def marker_evidence(text, marker_map):
    lines = text.splitlines()
    lower_lines = [line.lower() for line in lines]
    normalized_text = ' '.join(text.lower().split())
    evidence = {}
    for name, phrase in marker_map.items():
        needle = phrase.lower()
        normalized_needle = ' '.join(needle.split())
        matches = [index + 1 for index, line in enumerate(lower_lines)
                   if needle in line]
        if normalized_needle in normalized_text and not matches:
            for index in range(len(lines)):
                window = ' '.join(lines[index:index + 4]).lower()
                if normalized_needle in ' '.join(window.split()):
                    matches.append(index + 1)
                    break
            if not matches:
                matches = [None]
        evidence[name] = {
            'phrase': phrase,
            'found': bool(matches),
            'text_line_numbers': matches[:5],
        }
    return evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    args = parser.parse_args()
    del args
    if digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen source-gate config changed')
    if digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen source-gate contract changed')
    config = json.loads(CONFIG.read_text())
    papers = []
    for item in config['sources']:
        pdf = RAW / item['name']
        receipt = pdf.with_suffix(pdf.suffix + '.receipt.json')
        if not pdf.is_file() or not receipt.is_file():
            raise FileNotFoundError(f'Missing retained source or receipt: {pdf}')
        receipt_data = json.loads(receipt.read_text())
        actual_hash = hashlib.sha256(pdf.read_bytes()).hexdigest()
        if actual_hash != receipt_data['sha256'] or receipt_data['bytes'] != pdf.stat().st_size:
            raise ValueError(f'Receipt mismatch: {pdf}')
        text = extract_text(pdf)
        markers = marker_evidence(text, MARKERS[item['name']])
        papers.append({
            'name': item['name'],
            'arxiv_version': item['arxiv_version'],
            'url': item['url'],
            'role': item['role'],
            'pdf_bytes': pdf.stat().st_size,
            'pdf_sha256': actual_hash,
            'markers': markers,
            'all_markers_found': all(row['found'] for row in markers.values()),
            'text_lines': len(text.splitlines()),
        })
    all_markers = all(paper['all_markers_found'] for paper in papers)
    result = {
        'status': 'LOCAL_STRESS_TENSOR_EVIDENCE_GATE_PASSED' if all_markers else 'FAILED_PRESERVED',
        'all_markers_found': all_markers,
        'config_sha256': CONFIG_HASH,
        'contract_sha256': CONTRACT_HASH,
        'script_sha256': digest(Path(__file__).read_bytes()),
        'papers': papers,
        'decision': {
            'local_static_large_mass_stress_tensor_available': True,
            'reduced_order_background_backreaction_available': True,
            'specified_retarded_black_hole_stress_kernel_available': False,
            'physical_gravitational_QNM_shift_available': False,
            'state_and_particle_creation_dynamics_closed': False,
            'new_physics_claim': False,
            'implication': 'The retained primary sources support a local heavy-field background/backreaction branch. They do not supply the causal finite-mass metric response needed to compute a black-hole gravitational QNM shift.'
        },
        'limitations': [
            'Text-marker checks verify the local source wording and provenance, not every displayed equation.',
            'A static renormalized expectation value is not a retarded two-point susceptibility.',
            'The DeWitt-Schwinger approximation is a large-mass/local expansion and omits nonlocal particle creation effects.',
            'No metric perturbation, QNM solve, coefficient fit or observational inference was run.'
        ],
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Primary-source evidence gate for curved heavy-field stress tensors versus the missing retarded kernel.'
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'report': str(OUTPUT.relative_to(ROOT)),
                      'status': result['status'],
                      'all_markers_found': result['all_markers_found'],
                      'papers': len(papers)}, indent=2))
    if not all_markers:
        raise ValueError('One or more declared source markers were not found')


if __name__ == '__main__':
    main()
