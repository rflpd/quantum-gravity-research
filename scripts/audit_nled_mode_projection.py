#!/usr/bin/env python3
"""Audit stored mode calibration using exact rational Maxwell coefficients."""

from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = {
    'data/derived/nled-mode-projection-v1/projection_20260919T125814692758Z.json':
        '15ea872189ae12311a66e3eb44779a4941b77c4bca3b6d8c087676b87b7f3f93',
    'data/derived/nled-mode-projection-v1/projection_20260919T125847206747Z.json':
        '4a44987c9390d469d4a5d0e18cccbe62a187b80d5c2432872088a4af2df8e39d'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reference(task):
    r, eta, chi = (Fraction(task[k]) for k in ('radius', 'eta', 'chi'))
    f = 1-(1+eta)/r+eta/r**2
    sign = 1 if task['signature'] == 'euclidean' else -1
    H = [[Fraction(0) for _ in range(5)] for _ in range(5)]
    H[0][0], H[1][1] = 3*chi**2/(r**4*f), sign*3*chi**2*f/r**4
    H[0][2] = H[2][0] = 6*chi/(r**2*f)
    H[1][3] = H[3][1] = sign*6*chi*f/r**2
    H[2][2], H[3][3], H[4][4] = 6/f, sign*6*f, r**2
    return H


def main():
    config_path = ROOT/'config/discovery_nled_mode_projection_v1.json'
    config = json.loads(config_path.read_text())
    for name, sha in config['dependencies'].items():
        if digest(ROOT/name) != sha:
            raise ValueError(f'Dependency changed: {name}')
    expected_tasks = [dict(case, signature=s, order=o, dps=config['dps'])
                      for case in config['cases'] for s in config['signatures'] for o in config['angular_orders']]
    data = []
    largest = Decimal(0)
    for name, sha in RUNS.items():
        path = ROOT/name
        if digest(path) != sha:
            raise ValueError(f'Accepted ledger changed: {name}')
        row = json.loads(path.read_text())
        if row['config_sha256'] != digest(config_path) or row['dependencies'] != config['dependencies']:
            raise ValueError('Ledger/config mismatch')
        if row['status'] != 'PHYSICAL_MODE_MAXWELL_CALIBRATION_CHECKED' or not row['all_checks_pass']:
            raise ValueError('Unaccepted result')
        if [r['task'] for r in row['rows']] != expected_tasks:
            raise ValueError('Cases changed or missing')
        if len({w['pid'] for w in row['worker_timings']}) != 24 or any(w['native_threads'] != 1 for w in row['worker_timings']):
            raise ValueError('Worker/resource mismatch')
        if row['novelty_claim'] or any(row[k] is not None for k in (
                'full_curvature_mode_action', 'full_gravitational_action',
                'diffeomorphism_constraint_reduction', 'scattering_correction')):
            raise ValueError('Calibration promoted beyond scope')
        with localcontext() as context:
            context.prec = 70
            for item in row['rows']:
                H = reference(item['task'])
                for i in range(5):
                    for j in range(5):
                        expected = Decimal(H[i][j].numerator)/Decimal(H[i][j].denominator)
                        actual = Decimal(item['hessian'][i][j])
                        error = abs(actual-expected)/max(Decimal(1), abs(expected))
                        largest = max(largest, error)
                        if error >= Decimal('1e-35'):
                            raise ValueError('Exact rational reference mismatch')
        data.append({k: v for k, v in row.items() if k not in ('created_utc', 'elapsed_seconds', 'worker_timings')})
    if data[0] != data[1]:
        raise ValueError('Scientific replay mismatch')
    names = set(RUNS) | set(config['dependencies']) | {
        'config/discovery_nled_mode_projection_v1.json',
        'scripts/audit_nled_mode_projection.py',
        'docs/nled_mode_projection_results_20260919.md',
        'docs/nled_mode_gravity_next_gate_20260919.md',
        'docs/nled_mode_projection_environment_amendment_20260919.md',
        'docs/nled_variational_identity_20260919.md',
        'tests/test_nled_variational_identity.py'}
    names.update(str(p.relative_to(ROOT)) for p in (ROOT/'data/verification').glob('discovery_nled_mode_projection_*20260919.log')
                 if 'audit' not in p.name and 'checkpoint' not in p.name)
    names.add('data/verification/discovery_nled_variational_identity_tests_20260919.log')
    files = {name: {'bytes': (ROOT/name).stat().st_size, 'sha256': digest(ROOT/name)} for name in sorted(names)}
    print(json.dumps({'schema': 'nled-mode-projection-audit-v1', 'all_checks_pass': True,
                      'exact_scientific_replay': True, 'rational_oracle_matrix_entries_checked': 1200,
                      'max_normalized_rational_oracle_error_at_45_digit_storage': str(largest),
                      'independence': 'Fraction/Decimal explicit coefficients; no mpmath, NumPy or production imports',
                      'novelty_claim': False, 'files': files}, indent=2))


if __name__ == '__main__':
    main()
