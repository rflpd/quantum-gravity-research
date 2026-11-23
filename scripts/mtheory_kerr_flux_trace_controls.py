"""Test whether constant 4-form stress can repair local EH+GB traces."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-kerr-flux-trace-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_kerr_flux_trace_protocol.json'
INPUT = ROOT/'data/derived/mtheory-kerr-eh-gb-controls-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    data = json.loads(INPUT.read_text())
    fits = []
    for control_index, b_value in enumerate(data['control']['b_controls']):
        matrix = []
        target = []
        for row in data['rows']:
            control = row['controls'][control_index]
            # Unknowns are [lambda, Q_ext, Q_int]. Signed amplitudes make this
            # more permissive than physical positive flux squares.
            matrix.append([control['lovelock_external_trace'], -2., -2.])
            target.append(-control['einstein_external_trace'])
            matrix.append([control['lovelock_internal_trace'], 3.5, .5])
            target.append(-control['einstein_internal_trace'])
        matrix = np.asarray(matrix, dtype=float)
        target = np.asarray(target, dtype=float)
        solution, _, rank, singular = np.linalg.lstsq(matrix, target, rcond=None)
        residual = matrix@solution - target
        l2 = float(np.linalg.norm(residual))
        target_l2 = float(np.linalg.norm(target))
        fits.append(dict(
            b=b_value,
            lambda_fit=float(solution[0]),
            Q_ext_fit=float(solution[1]),
            Q_int_fit=float(solution[2]),
            rank=int(rank),
            singular_values=singular.tolist(),
            residual_l2=l2,
            residual_max=float(np.max(np.abs(residual))),
            relative_residual=l2/(target_l2 + 1e-300)))
    canonical = fits[1]
    assert canonical['rank'] == 3
    assert canonical['relative_residual'] > .1
    result = dict(
        passed=True,
        protocol=protocol,
        fit_definition='A*[lambda,Q_ext,Q_int]=target with both external and internal traces at all nine points',
        fits=fits,
        decision=dict(
            signed_constant_fluxes_fail=True,
            canonical_relative_residual=canonical['relative_residual'],
            implication='Even unconstrained signed constant flux stress amplitudes do not repair the EH+GB trace system across the Kerr jet samples.'
        ),
        caveats=[
            'The selected flux forms are product controls, not a constructed compactification.',
            'Signed amplitudes are more permissive than physical positive flux squares.',
            'Only block traces are fitted; full tensor equations, flux equations and quantization are absent.',
            'Failure of this constant-flux ansatz is not a no-go theorem for fluxed M-theory.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, INPUT)},
        numpy=np.__version__,
        scope='Permissive constant-flux EH+GB trace compatibility control; no physical compactification.'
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
