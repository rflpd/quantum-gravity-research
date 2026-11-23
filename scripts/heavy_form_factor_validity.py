"""Audit finite-mass form-factor truncation at a saved Schwarzschild scale."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import time

import mpmath as mp

from geometry_bridge_benchmark import ROOT, digest
from retarded_response_calibration import fhat_closed, low_energy_series, series_coefficients

CONFIG = ROOT / 'config/discovery_heavy_form_factor_v1.json'
CONFIG_HASH = '50506f9c7904d5b0f5a39e7a1327c3ab32c07dff747e8e01d87730aad88c4e61'
OUTPUT = ROOT / 'data/derived/heavy-form-factor-v1/report.json'


def load_config():
    if digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError('Frozen heavy-form-factor config changed')
    config = json.loads(CONFIG.read_text())
    if shutil.disk_usage(ROOT).free < config['resources']['free_disk_bytes_min']:
        raise ValueError('Declared free-disk reserve would be breached')
    for name, expected in config['dependencies'].items():
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    return config


def serial(value):
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 70)
    if isinstance(value, mp.mpc):
        return {'real': mp.nstr(value.real, 70),
                'imag': mp.nstr(value.imag, 70)}
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def complex_low_energy_series(q, terms):
    """Evaluate the same convergent series for complex q without dropping Im(q)."""
    q = mp.mpc(q)
    if abs(q) >= 4:
        raise ValueError('Complex series is certified only for |q|<4')
    coefficients = series_coefficients(terms + 1)
    values = [mp.mpf(c.numerator) / c.denominator for c in coefficients]
    total = sum(c * q**j for j, c in enumerate(values[:-1], start=1))
    bound = abs(values[-1] * q**(terms + 1)) / (1 - abs(q) / 4)
    return total, bound


def calculate(config):
    calculation = config['calculation']
    omega = mp.mpc(calculation['omega_real'], calculation['omega_imag'])
    terms = calculation['series_terms']
    coefficient_one = mp.mpf(series_coefficients(1)[0].numerator) / \
        series_coefficients(1)[0].denominator
    rows = []
    for u_text in calculation['u_mM']:
        u = mp.mpf(u_text)
        q = -(omega / u)**2
        exact = fhat_closed(q)
        series_rows = []
        for count in terms:
            approximation, bound = complex_low_energy_series(q, count)
            residual = abs(approximation - exact)
            series_rows.append({
                'terms': count,
                'approximation': approximation,
                'absolute_residual': residual,
                'analytic_remainder_bound': bound,
                'bound_pass': residual <= bound + mp.mpf(calculation['remainder_tolerance']),
                'relative_residual_to_exact': residual / max(mp.mpf(1), abs(exact)),
            })
        leading = coefficient_one * q
        rows.append({
            'u_mM': u_text,
            'q': q,
            'abs_q': abs(q),
            'exact_fhat': exact,
            'leading_local_term_a1q': leading,
            'leading_term_relative_difference': abs(exact-leading) / max(mp.mpf(1), abs(exact)),
            'series': series_rows,
            'all_remainder_bounds_pass': all(row['bound_pass'] for row in series_rows),
        })
    return {
        'status': 'FINITE_MASS_FORM_FACTOR_AUDIT_NOT_BLACK_HOLE_PREDICTION',
        'all_checks_pass': all(row['all_remainder_bounds_pass'] for row in rows),
        'mode_scale': calculation['saved_schwarzschild_mode'],
        'assumption': calculation['series_domain'],
        'rows': rows,
        'interpretation': 'This tests the known flat scalar tensor form factor at a frequency-to-mass scale. It does not provide a curved stress kernel, a corrected black-hole background or a QNM shift.',
        'limitations': [
            'The momentum was set to p=0 as a declared flat-space scale control; local curved spatial momenta are not inferred.',
            'The saved Schwarzschild frequency is used only as a dimensionless scale, not as an argument of a black-hole response function.',
            'The form factor is a known one-loop scalar result; no new physics or independent loop calculation is claimed.',
            'The local heavy-field curvature coefficient and the finite nonlocal response still require a curved-state matching calculation.'
        ]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    args = parser.parse_args()
    del args
    config = load_config()
    started = time.monotonic()
    created = datetime.now(timezone.utc)
    with mp.workdps(config['resources']['mpmath_dps']):
        result = serial(calculate(config))
    result.update(
        created_utc=created.isoformat(),
        config_sha256=CONFIG_HASH,
        script_sha256=digest(Path(__file__).read_bytes()),
        dependencies=config['dependencies'],
        elapsed_seconds=time.monotonic() - started,
        workers=1,
        versions={'mpmath': mp.__version__})
    payload = json.dumps(result, indent=2, allow_nan=False) + '\n'
    if len(payload.encode()) > config['resources']['derived_bytes_max']:
        raise ValueError('Heavy form-factor ledger ceiling exceeded')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(payload)
    print(json.dumps({'report': str(OUTPUT.relative_to(ROOT)),
                      'status': result['status'],
                      'all_checks_pass': result['all_checks_pass'],
                      'bytes': OUTPUT.stat().st_size,
                      'elapsed_seconds': result['elapsed_seconds']}, indent=2))


if __name__ == '__main__':
    main()
