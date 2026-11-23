"""Test no-flux 11D Einstein+Gauss-Bonnet traces on Kerr radion jets."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-kerr-eh-gb-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_kerr_eh_gb_protocol.json'
SCALAR = ROOT/'data/derived/sgb-scalar-fullfield-v1/report.json'
JET_SOURCE = ROOT/'scripts/mtheory_kerr_radion_jet_controls.py'
LOVE_SOURCE = ROOT/'scripts/mtheory_kerr_lovelock_controls.py'
sys.path.insert(0, str(ROOT/'scripts'))
from sgb_kerr_source import metric_function  # noqa: E402
from mtheory_kerr_radion_jet_controls import extended_gb  # noqa: E402
from mtheory_kerr_lovelock_controls import lovelock_tensor  # noqa: E402


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    scalar_data = json.loads(SCALAR.read_text())
    saved = next(item for item in scalar_data['results'] if item['a'] == 0.85)
    coefficients = {int(k): np.array(v) for k, v in saved['coefficients128'].items()}
    fn = metric_function()
    spin = .85
    r_plus = 1 + np.sqrt(1 - spin*spin)
    probes = [(1.2, .2), (2., -.6), (5., .7), (1.35, -.2), (2.5, .6),
              (4., -.7), (1.6, .45), (3., -.35), (6., .15)]
    b_controls = [.1, 1/np.sqrt(63), 1.]
    rows = []
    for factor, u in probes:
        r = factor*r_plus
        controls = []
        for b_value in b_controls:
            gb, _, _, metric, inverse, riemann, lowered = extended_gb(
                fn, spin, r, u, coefficients, b=b_value,
                return_geometry=True)
            ricci = np.einsum('abad->bd', riemann)
            scalar = float(np.einsum('ab,ab', inverse, ricci))
            einstein = ricci - .5*metric*scalar
            lovelock = lovelock_tensor(metric, inverse, riemann, lowered, gb)
            einstein_mixed = inverse@einstein
            lovelock_mixed = inverse@lovelock
            e_ext = float(np.trace(einstein_mixed[:4, :4]))
            e_int = float(np.trace(einstein_mixed[4:, 4:]))
            h_ext = float(np.trace(lovelock_mixed[:4, :4]))
            h_int = float(np.trace(lovelock_mixed[4:, 4:]))
            lambda_ext = -e_ext/h_ext if abs(h_ext) > 1e-14 else None
            lambda_int = -e_int/h_int if abs(h_int) > 1e-14 else None
            residual_int_at_ext = (e_int + lambda_ext*h_int
                                   if lambda_ext is not None else None)
            residual_ext_at_int = (e_ext + lambda_int*h_ext
                                   if lambda_int is not None else None)
            controls.append(dict(
                b=b_value, gb11=gb,
                einstein_external_trace=e_ext,
                einstein_internal_trace=e_int,
                lovelock_external_trace=h_ext,
                lovelock_internal_trace=h_int,
                lambda_required_external=lambda_ext,
                lambda_required_internal=lambda_int,
                internal_residual_at_external_lambda=residual_int_at_ext,
                external_residual_at_internal_lambda=residual_ext_at_int))
        rows.append(dict(r_over_rplus=factor, u=u, r=r, controls=controls))

    # The canonical b control must fail the necessary compatibility test in
    # both ways: one constant lambda cannot satisfy all external traces.
    canonical = [row['controls'][1]['lambda_required_external'] for row in rows]
    assert max(canonical) - min(canonical) > 1e-3
    assert any(abs(item['internal_residual_at_external_lambda']) > 1e-6
               for row in rows for item in row['controls'])
    result = dict(
        passed=True,
        control=dict(spin=spin, r_plus=r_plus, b_controls=b_controls,
                     equation='E_AB + lambda H_AB = 0', points=len(rows)),
        rows=rows,
        decision=dict(
            constant_lambda_external_incompatible=True,
            external_internal_trace_mismatch=True,
            implication='The no-flux warped Kerr jet cannot satisfy the necessary external and internal trace equations with one constant GB coefficient under these controls.'
        ),
        caveats=[
            'Trace equations are necessary, not sufficient; the full tensor equations are not solved here.',
            'No flux stress, R4 completion, shape modes, localized sources or full scalar equation are included.',
            'The scalar jets and b values are reused controls, not a higher-dimensional solution.',
            'This falsifies one restricted no-flux ansatz, not the full 11D theory.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SCALAR, JET_SOURCE, LOVE_SOURCE)},
        numpy=np.__version__,
        scope='Local no-flux EH+GB trace compatibility control; no global compactification or physical rotating solution.'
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
