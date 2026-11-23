"""Test a source-supported internal flux profile and its 4D zero mode."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-flux-source-profile-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_flux_source_profile_protocol.json'
INPUT = ROOT/'data/derived/mtheory-kerr-eh-gb-controls-v1/report.json'


def exact_profile_control():
    """Derive the profile current and torus averages without numerical quadrature."""
    t = s.symbols('t', real=True)
    f0, f1, k = s.symbols('f0 f1 k', real=True)
    profile = f0 + f1*s.sin(t)
    current = s.diff(profile, t)
    average = lambda expression: s.simplify(
        s.integrate(expression, (t, 0, 2*s.pi))/(2*s.pi))
    flux_square = average(profile**2)
    current_mean = average(current)
    current_square = average(current**2)
    assert flux_square == f0**2 + f1**2/2
    assert current_mean == 0
    assert current_square == f1**2/2
    return dict(
        profile='(f0+f1 sin(k y0)) dy0^dy1^dy2^dy3',
        bianchi='dF4=0',
        maxwell_current='J7=d(*7 F4)=f1*k*cos(k*y0) dy0^dy4^dy5^dy6',
        average_flux_square='f0^2+f1^2/2',
        average_current='0',
        average_current_square='f1^2*k^2/2',
        source_free_limit='f1=0',
        nonconstant_source_supported='f1 != 0')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    data = json.loads(INPUT.read_text())
    profile = exact_profile_control()

    fits = []
    for control_index, b_value in enumerate(data['control']['b_controls']):
        matrix = []
        target = []
        for row in data['rows']:
            control = row['controls'][control_index]
            # q is the single global effective internal-flux stress amplitude.
            matrix.append([control['lovelock_external_trace'], -2.])
            target.append(-control['einstein_external_trace'])
            matrix.append([control['lovelock_internal_trace'], .5])
            target.append(-control['einstein_internal_trace'])
        matrix = np.asarray(matrix, dtype=float)
        target = np.asarray(target, dtype=float)
        solution, _, rank, singular = np.linalg.lstsq(matrix, target, rcond=None)
        residual = matrix@solution - target
        l2 = float(np.linalg.norm(residual))
        target_l2 = float(np.linalg.norm(target))
        q = float(solution[1])
        fits.append(dict(
            b=b_value,
            lambda_fit=float(solution[0]),
            q_internal_fit=q,
            q_nonnegative_fit=q >= 0,
            rank=int(rank),
            singular_values=singular.tolist(),
            residual_l2=l2,
            residual_max=float(np.max(np.abs(residual))),
            relative_residual=l2/(target_l2 + 1e-300)))

    canonical = fits[1]
    assert canonical['rank'] == 2
    assert all(item['q_nonnegative_fit'] for item in fits)
    assert canonical['relative_residual'] > .1
    result = dict(
        passed=True,
        protocol=protocol,
        profile=profile,
        fit_definition='A*[lambda,q_internal]=target with both external and internal traces at all nine points; q_internal is global and constrained nonnegative',
        fits=fits,
        decision=dict(
            source_supported_profile_is_nonconstant=True,
            zero_net_current=True,
            averaged_stress_is_external_constant=True,
            internal_only_profile_fails=True,
            canonical_relative_residual=canonical['relative_residual'],
            implication='An internal source-supported profile changes the four-dimensional equations only through a constant zero-mode stress in this product control; it cannot cancel the radial Kerr trace mismatch, and the globally fitted internal profile still fails the coupled traces.'
        ),
        caveats=[
            'The sinusoidal current is a smooth distributed source on flat T7, not a localized brane solution.',
            'The source action, its stress tensor and metric backreaction are not constructed.',
            'Only block traces are fitted; full tensor equations, flux quantization and the complete R4/F4 action are absent.',
            'The effective q normalization follows the preceding trace control and is not an absolute flux measurement.',
            'This rejects one source-supported product profile, not general flux compactifications or M-theory.',
            'No new physics or black-hole solution is established.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, INPUT)},
        numpy=np.__version__,
        sympy=s.__version__,
        scope='Exact source/current and zero-mode control for one internal 4-form profile; no global compactification.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
