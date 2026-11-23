#!/usr/bin/env python3
"""Challenge reconstruction from screening residues and one shift equation."""

import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/worldsheet-reconstruction-v1/report.json'
SOURCE = ROOT / 'data/raw/horizon-phase-v1/2104.07233v3.pdf'
SOURCE_SHA = '626d8199d697229af37dd00ee027b8bd3c6b63edaa4b02b9cd093435d84a1e81'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def factor(z, epsilon=0):
    return mp.exp(epsilon * mp.sin(2 * mp.pi * z))


def reflection(z, epsilon=0):
    return factor(z, epsilon) * mp.gamma(1 - z) / mp.gamma(1 + z)


def residue(n, step, epsilon=0):
    # The symmetric average cancels the first regular Laurent coefficient.
    return step * (reflection(n + step, epsilon) - reflection(n - step, epsilon)) / 2


def calculate():
    if sha(SOURCE) != SOURCE_SHA:
        raise ValueError('Archived primary source hash changed')
    with mp.workdps(60):
        epsilon = mp.mpf('.1')
        points = [mp.mpc(a, b) for a, b in (('.2', '.15'), ('-.3', '.2'), ('.37', '-.11'))]
        identities = []
        for z in points:
            for deformation in (mp.mpf(0), epsilon):
                identities.append(dict(
                    z=str(z), epsilon=str(deformation),
                    reflection_error=float(abs(reflection(z, deformation) * reflection(-z, deformation) - 1)),
                    recurrence_error=float(abs(reflection(z + 1, deformation) /
                        (-reflection(z, deformation) / (z * (z + 1))) - 1)),
                    periodicity_error=float(abs(factor(z + 1, deformation) / factor(z, deformation) - 1))))
        residues = []
        for n in range(1, 7):
            expected = mp.mpf(-1)**n / (mp.factorial(n - 1) * mp.factorial(n))
            for deformation in (mp.mpf(0), epsilon):
                errors = []
                for step in ('1e-5', '1e-7', '1e-9'):
                    value = residue(n, mp.mpf(step), deformation)
                    errors.append(dict(step=step, value=mp.nstr(value, 30),
                                       relative_error=float(abs(value / expected - 1))))
                residues.append(dict(n=n, epsilon=str(deformation),
                                     expected=mp.nstr(expected, 30), refinements=errors))
        continuum = []
        for y_text in ('.05', '.1', '.2'):
            y = mp.mpf(y_text)
            expected_phase = epsilon * mp.sinh(2 * mp.pi * y)
            ratio = reflection(1j * y, epsilon) / reflection(1j * y)
            phase_curvature = mp.diff(lambda v: mp.im(mp.log(factor(1j * v, epsilon))), y, 2)
            curvature = epsilon * (2 * mp.pi)**2 * mp.sinh(2 * mp.pi * y)
            continuum.append(dict(y=y_text, phase=float(mp.arg(ratio)),
                phase_error=float(abs(mp.arg(ratio) - expected_phase)),
                unit_modulus_error=float(max(abs(abs(reflection(1j * y, e)) - 1)
                                            for e in (mp.mpf(0), epsilon))),
                phase_curvature=float(phase_curvature),
                curvature_error=float(abs(phase_curvature - curvature)),
                linear_subtracted_phase=float(expected_phase - epsilon * 2 * mp.pi * y)))
        identity_max = max(row[key] for row in identities
                           for key in ('reflection_error', 'recurrence_error', 'periodicity_error'))
        finest_max = max(row['refinements'][-1]['relative_error'] for row in residues)
        checks = dict(
            identities=identity_max < 1e-45,
            residues=finest_max < 1e-14,
            residue_convergence=all(row['refinements'][i+1]['relative_error'] <
                                   row['refinements'][i]['relative_error']
                                   for row in residues for i in (0, 1)),
            unit_modulus=max(row['unit_modulus_error'] for row in continuum) < 1e-45,
            phase_formula=max(row['phase_error'] for row in continuum) < 1e-45,
            curvature_formula=max(row['curvature_error'] for row in continuum) < 1e-45,
            distinct_nonaffine_phase=min(row['linear_subtracted_phase'] for row in continuum) > 0,
        )
        return dict(status='SCREENING_RESIDUE_AND_SINGLE_SHIFT_NONUNIQUENESS',
                    script_sha256=sha(Path(__file__)), source_sha256=sha(SOURCE),
                    mpmath_version=mp.__version__, precision_digits=60,
                    epsilon='.1', identities=identities, residues=residues,
                    continuum=continuum, maximum_identity_error=identity_max,
                    maximum_finest_residue_relative_error=finest_max,
                    checks=checks, all_checks_pass=all(checks.values()),
                    limitations=[
                        'Only the bosonic nonperturbative factor and its screening pole family.',
                        'Not a crossing-consistent full CFT or physical alternative string model.',
                        'Magnitude on imaginary z is not Lorentzian black-hole S-matrix unitarity.',
                        'Ambiguity has extreme complex-plane growth; no physical growth bound derived.',
                        'No claim of novelty; no measurement or evidence for many-worlds.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Saved reconstruction gate differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ('identities', 'residues')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Reconstruction gate failed; report retained')
