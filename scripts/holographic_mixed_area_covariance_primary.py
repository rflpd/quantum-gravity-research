#!/usr/bin/env python3
"""High precision comparison to the independently derived primary control."""
import hashlib
import json
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-area-covariance-v1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    mp.mp.dps = 80
    exact = mp.mpf(639)/10 + mp.pi*(324-459*mp.sqrt(2))/16
    # Positive independent integration variable u=tanh(Y), from the review.
    integral = mp.mpf(9)/2*mp.quad(
        lambda u: u**4*(1-u*u)/(mp.sqrt(2)+mp.sqrt(1-u*u))**2,
        [0, mp.mpf('.5'), mp.mpf('.9'), 1])
    prior = json.loads((OUT/'report.json').read_text())
    numerical = next(r['Gamma'] for r in prior['comparisons'] if r['T'] == 0)
    exact_error = abs(integral-exact)/abs(exact)
    numerical_error = abs(mp.mpf(numerical)-exact)/abs(exact)
    lower = 9/(35*(3+2*mp.sqrt(2)))
    upper = mp.mpf(9)/70
    gates = {'positive_integral_vs_closed_form': bool(exact_error < mp.mpf('1e-60')),
             'parent_quadrature_vs_closed_form': bool(numerical_error < mp.mpf('1e-11')),
             'strict_analytic_bounds': bool(lower < exact < upper)}
    paths = [Path(__file__), OUT/'report.json',
             ROOT/'docs/holographic_mixed_area_covariance_review_20261024.md',
             ROOT/'docs/holographic_mixed_area_covariance_launch_20261024.md']
    receipt = {'scope': 'Primary control only; no complete quantum entropy',
        'inputs': {str(p.relative_to(ROOT)): sha(p) for p in paths},
        'decimal_precision': mp.mp.dps, 'mpmath': mp.__version__,
        'exact_formula': '639/10 + pi*(324-459*sqrt(2))/16',
        'exact_value': str(exact), 'positive_integral': str(integral),
        'exact_relative_error': str(exact_error),
        'parent_relative_error': str(numerical_error),
        'gates': gates, 'all_pass': all(gates.values())}
    with (OUT/'primary_comparison.json').open('x') as f:
        json.dump(receipt, f, indent=2)
        f.write('\n')
    print(json.dumps(receipt))
    return 0 if receipt['all_pass'] else 2


if __name__ == '__main__':
    raise SystemExit(run())
