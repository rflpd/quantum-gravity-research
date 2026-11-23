#!/usr/bin/env python3
"""Frequency-weight removal for the retained local quartic master equation."""

import json
from pathlib import Path
import platform

import sympy as sp

from geometry_bridge_benchmark import ROOT, digest
from quartic_sign_audit import load_matching, odd_bracket


def transformation_check():
    w, wx, wxx, U, omega2 = sp.symbols('w wx wxx U omega2', positive=True)
    amplitude = w ** sp.Rational(-1, 4)
    speed = sp.sqrt(w)
    ax = sp.diff(amplitude, w) * wx
    axx = sp.diff(amplitude, w, 2) * wx**2 + sp.diff(amplitude, w) * wxx
    first_derivative = sp.simplify(2 * ax * speed + amplitude * sp.diff(speed, w) * wx)
    effective = U / w + wxx / (4 * w**2) - 5 * wx**2 / (16 * w**3)
    residual = sp.simplify((axx + (omega2 * w - U) * amplitude) /
                           (amplitude * w) - (omega2 - effective))
    wrong_without_amplitude = sp.simplify(sp.diff(speed, w) * wx / w)
    return {'first_derivative_residual': str(first_derivative),
            'zeroth_derivative_residual': str(residual),
            'omitting_amplitude_rescaling_leaves_first_derivative': str(wrong_without_amplitude),
            'passed': first_derivative == 0 and residual == 0 and wrong_without_amplitude != 0}


def operator_expressions():
    r, M, J, omega2 = sp.symbols('r M J omega2', positive=True)
    f = 1 - 2 * M / r
    dt = -1024 * M**9 / r**9 + 1408 * M**10 / r**10
    dr = -4608 * M**9 / r**9 + 8576 * M**10 / r**10
    s1 = (dt + dr) / 2
    w1 = 16128 * f * M**8 / r**8
    V0 = J / r**2 - 6 * M / r**3
    V1 = -256 * M**8 * odd_bracket(J, M, r, 0) / r**12
    original_V1 = -256 * M**8 * odd_bracket(J, M, r, omega2) / r**12
    weight_residual = sp.simplify(-f * sp.diff(original_V1, omega2) - w1)
    w1xx = f * sp.diff(f * sp.diff(w1, r), r)
    U0 = f * V0
    pieces = {'background': s1 * V0, 'explicit_potential': f * V1,
              'frequency_weight': -w1 * U0, 'amplitude_derivative': w1xx / 4}
    radial_speed1 = sp.factor(s1 - f * w1 / 2)
    return {'r': r, 'M': M, 'J': J, 'f': f, 'dt': dt, 'dr': dr,
            'U0': U0, 'pieces': pieces, 'speed1': radial_speed1,
            'w1': w1, 'weight_residual': weight_residual}


def local_terms():
    operator = operator_expressions()
    r, M, J = (operator[key] for key in ('r', 'M', 'J'))
    pieces = operator['pieces']
    w1, weight_residual = operator['w1'], operator['weight_residual']
    radial_speed1 = operator['speed1']
    samples = []
    for ell in (2, 3, 10):
        for radius in (sp.Rational(5, 2), sp.Integer(3), sp.Integer(6)):
            substitutions = {M: 1, r: radius, J: ell * (ell + 1)}
            values = {key: sp.factor(value.subs(substitutions)) for key, value in pieces.items()}
            samples.append({'ell': ell, 'r_over_M': str(radius),
                            'delta_U_per_b1_at_M1': {key: str(value) for key, value in values.items()},
                            'total': str(sum(values.values())),
                            'omitted_if_weight_is_discarded': str(values['frequency_weight'] + values['amplitude_derivative'])})
    return {'frequency_weight_extraction_residual': str(weight_residual),
            'w1': str(sp.factor(w1)), 'dr_dy_first_order_coefficient': str(radial_speed1),
            'effective_potential_first_order_pieces': {key: str(sp.factor(value)) for key, value in pieces.items()},
            'samples': samples,
            'asymptotic_weight_correction': str(sp.limit(w1, r, sp.oo)),
            'GR_horizon_weight_correction': str(w1.subs(r, 2 * M)),
            'passed': weight_residual == 0 and sp.limit(w1, r, sp.oo) == 0
                      and w1.subs(r, 2 * M) == 0}


def calculate():
    matching = load_matching()
    generic, local = transformation_check(), local_terms()
    return {'status': 'LOCAL_QUARTIC_FREQUENCY_WEIGHT_TRANSFORMATION_NOT_QNM',
            'python_version': platform.python_version(), 'sympy_version': sp.__version__,
            'source': matching['cardoso_kimura_maselli_senatore']['url'],
            'source_pdf_sha256': matching['artifacts']['data/raw/physics-bridge-references/quartic-sign-v1/cardoso_1808.08962v3.pdf'],
            'input_script_sha256': digest((ROOT / 'scripts/quartic_sign_audit.py').read_bytes()),
            'script_sha256': digest(Path(__file__).read_bytes()),
            'generic_transformation': generic, 'axial_local_control': local,
            'all_checks_pass': generic['passed'] and local['passed'],
            'physical_gravitational_QNM_shift': None,
            'limitations': ['Source quartic EFT only; not the full massive-scalar effective action.',
                            'Cubic terms remain required for the full heavy-field model.',
                            'Fixed-r first-order expressions are nonuniform at the shifted horizon.',
                            'No boundary-value solve, QNM regularization or causal finite-mass kernel.',
                            'Exact symbolic transformation is known mathematics, not a discovery.']}


if __name__ == '__main__':
    result = calculate()
    output = ROOT / 'data/derived/quartic-liouville-control-v1/report.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + '\n')
    if not result['all_checks_pass']:
        raise AssertionError('Transformation checks failed; report retained')
    print(json.dumps({'report': str(output.relative_to(ROOT)), 'all_checks_pass': True}))
