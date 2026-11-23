#!/usr/bin/env python3
"""First-order horizon-adapted local quartic operator and Frobenius control."""

import json
from pathlib import Path
import platform

import sympy as sp

from geometry_bridge_benchmark import ROOT, digest
from quartic_liouville_control import operator_expressions
from quartic_sign_audit import load_matching


def horizon_operator():
    source = operator_expressions()
    r, M, J, f = (source[key] for key in ('r', 'M', 'J', 'f'))
    h = sp.Rational(5, 4)*M
    # r = R + b1*h; expressions below use r as the new R symbol.
    a1 = sp.factor(source['speed1'] + h*sp.diff(f, r))
    u1 = sp.factor(sum(source['pieces'].values()) + h*sp.diff(source['U0'], r))
    dt1 = source['dt'] + h*sp.diff(f, r)
    dr1 = source['dr'] + h*sp.diff(f, r)
    at_horizon = lambda expression: sp.factor(expression.subs(r, 2*M))
    slope0 = at_horizon(sp.diff(f, r))
    slope1 = at_horizon(sp.diff(a1, r))
    metric_slope1 = at_horizon((sp.diff(dt1, r) + sp.diff(dr1, r))/2)
    zeros = [at_horizon(expression) for expression in (dt1, dr1, a1, u1)]
    return {'horizon_shift_per_b1': str(h),
            'speed_correction_in_fixed_horizon_coordinate': str(a1),
            'potential_correction_in_fixed_horizon_coordinate': str(u1),
            'horizon_residuals_metric_t_metric_r_speed_potential': [str(v) for v in zeros],
            'slope_GR': str(slope0), 'slope_correction': str(slope1),
            'metric_slope_correction': str(metric_slope1),
            'quadratic_speed_GR': str(at_horizon(sp.diff(f, r, 2))/2),
            'quadratic_speed_correction': str(at_horizon(sp.diff(a1, r, 2))/2),
            'potential_slope_GR': str(at_horizon(sp.diff(source['U0'], r))),
            'potential_slope_correction': str(at_horizon(sp.diff(u1, r))),
            'unshifted_speed_residual': str(at_horizon(source['speed1'])),
            'unshifted_potential_residual': str(at_horizon(sum(source['pieces'].values()))),
            'passed': all(v == 0 for v in zeros) and slope1 == metric_slope1
                      and at_horizon(source['speed1']) != 0}


def frobenius_check():
    z, A, B, C, p, c = sp.symbols('z A B C p c', nonzero=True)
    speed = A*z+B*z**2
    # Divide phi=z^p*(1+c*z) and its derivatives by z^p before expansion.
    phi = 1+c*z
    phi1 = p/z+c*(p+1)
    phi2 = p*(p-1)/z**2+c*p*(p+1)/z
    omega2 = -A**2*p**2
    residual = sp.expand(speed**2*phi2+speed*sp.diff(speed,z)*phi1+(omega2-C*z)*phi)
    c1 = (C-A*B*p*(2*p+1))/(A**2*(2*p+1))
    first = sp.factor(residual.coeff(z,1).subs(c,c1))
    leading = sp.factor(residual.coeff(z,0))
    wrong = sp.factor(residual.coeff(z,1).subs(c,C/(A**2*(2*p+1))))
    return {'ingoing_exponent': '-I*omega/A for exp(-I*omega*t)',
            'first_series_coefficient': str(c1),
            'leading_residual': str(leading), 'next_residual': str(first),
            'omitting_quadratic_speed_residual': str(wrong),
            'excluded_resonance': '2*p+1=0 requires a separate series treatment',
            'passed': leading == 0 and first == 0 and wrong != 0}


def calculate():
    matching = load_matching()
    horizon, series = horizon_operator(), frobenius_check()
    return {'status': 'QUARTIC_HORIZON_SERIES_NOT_QNM',
            'python_version': platform.python_version(), 'sympy_version': sp.__version__,
            'source': matching['cardoso_kimura_maselli_senatore']['url'],
            'source_pdf_sha256': matching['artifacts']['data/raw/physics-bridge-references/quartic-sign-v1/cardoso_1808.08962v3.pdf'],
            'input_script_sha256': digest((ROOT/'scripts/quartic_liouville_control.py').read_bytes()),
            'script_sha256': digest(Path(__file__).read_bytes()),
            'horizon': horizon, 'frobenius': series,
            'all_checks_pass': horizon['passed'] and series['passed'],
            'physical_gravitational_QNM_shift': None,
            'limitations': ['First order in source coupling b1; local quartic axial sector only.',
                            'Series regularity is checked through its first correction only.',
                            'Products of first-order coefficients must be truncated consistently.',
                            'No global QNM solve, cubic contribution, or complete heavy-field matching.',
                            'No new physics or independently replicated discovery.']}


if __name__ == '__main__':
    result = calculate()
    output = ROOT/'data/derived/quartic-horizon-control-v1/report.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2)+'\n')
    if not result['all_checks_pass']:
        raise AssertionError('Horizon checks failed; report retained')
    print(json.dumps({'report': str(output.relative_to(ROOT)), 'all_checks_pass': True}))
