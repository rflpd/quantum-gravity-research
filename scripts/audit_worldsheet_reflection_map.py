#!/usr/bin/env python3
"""Extract the bosonic gamma reflection factor from integral C coefficients."""

import argparse
import json
from pathlib import Path

import mpmath as mp

import worldsheet_bootstrap_control as control


OUT = control.OUT.with_name('reflection_map_20260930.json')


def extract(a, c, d, b):
    u = 2*a-b
    z = b*u
    ratio = control.coefficient((a, c, d), b) / control.coefficient((b-a, c, d), b)
    return b**(2-2*z) * control.gamma_ratio((a+c-d)/b) * control.gamma_ratio((a+d-c)/b) / (
        z * control.gamma_ratio(u/b) * ratio)


def calculate():
    original = json.loads(control.OUT.read_text())
    if original['script_sha256'] != control.sha(Path(control.__file__)):
        raise ValueError('Original bootstrap implementation changed')
    if original['protocol_sha256'] != control.sha(control.PROTOCOL):
        raise ValueError('Frozen protocol changed')
    metadata = control.source()
    if original['source'] != metadata:
        raise ValueError('Source receipt changed')
    with mp.workdps(40):
        rows, spreads = [], []
        for label, b in (('rational_16_25', mp.mpf('.8')),
                         ('irrational_inverse_sqrt2', mp.power(2, -mp.mpf(1)/4))):
            a = b*mp.mpc('.5', '.15')
            j = a/b
            level = 2+1/b**2
            t = -1/b**2
            z = (2*j-1)/(level-2)
            expected = mp.gamma(1-z)/mp.gamma(1+z)
            values = []
            for index, (_, c, d) in enumerate(control.fixtures(b)):
                actual = extract(a, c, d, b)
                values.append(actual)
                rows.append(dict(level=label, spectator=index, k_cigar=float(level),
                    factor=control.complex_record(actual), expected=control.complex_record(expected),
                    relative_error=float(abs(actual/expected-1)), modulus_error=float(abs(abs(actual)-1)),
                    casimir_map_error=float(abs((-j)*(-j+1)/t + j*(j-1)/(level-2))),
                    gamma_argument_error=float(abs((2*(-j)+1)/t-z))))
            spreads.append(float(abs(values[0]/values[1]-1)))
        maximum = max(row['relative_error'] for row in rows)
        checks = dict(reflection=maximum < 1e-16, spectator=max(spreads) < 1e-16,
                      unit_modulus=max(row['modulus_error'] for row in rows) < 1e-16,
                      conventions=max(row[key] for row in rows for key in
                                      ('casimir_map_error', 'gamma_argument_error')) < 1e-30)
    return dict(status='THREE_POINT_TO_BOSONIC_REFLECTION_FACTOR_CONTROL',
                source_sha256=metadata['sha256'], bootstrap_report_sha256=control.sha(control.OUT),
                script_sha256=control.sha(Path(__file__)), mpmath_version=mp.__version__, precision_digits=40,
                rows=rows, spectator_spreads=spreads, maximum_relative_error=maximum,
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Independent integral evaluation, shared analytic reflection identities.',
                             'Nonperturbative factor in explicit normalization, not full coset amplitude.',
                             'No Lorentzian state preparation or worldsheet moduli integral performed.',
                             'Does not identify scattering phases with phases of a TFD state.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Saved reflection map differs')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Reflection map failed; receipt retained')
