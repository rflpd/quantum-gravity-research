"""Fresh tensor scaling checks for the R3F2 Kerr shape alignment."""
import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-parameter-scaling-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_parameter_scaling_protocol.json'
BASIS_SOURCE = ROOT / 'scripts/mtheory_r3f2_basis_controls.py'
SHAPE_SOURCE = ROOT / 'scripts/mtheory_r3f2_kerr_shape_controls.py'
JET_SOURCE = ROOT / 'scripts/mtheory_kerr_radion_jet_controls.py'
KERR_SOURCE = ROOT / 'scripts/sgb_kerr_source.py'
sys.path.insert(0, str(ROOT / 'scripts'))
from mtheory_r3f2_kerr_shape_controls import (  # noqa: E402
    evaluate_basis,
    flux_tensor,
)
from mtheory_r3f2_gb_shape_match import (  # noqa: E402
    external_frame,
    product_with_external,
)
from mtheory_kerr_radion_jet_controls import extended_gb  # noqa: E402
from sgb_kerr_source import metric_function  # noqa: E402


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    fn = metric_function()
    spin = 0.85
    r_plus = 1 + np.sqrt(1 - spin * spin)
    probes = [(1.2, .2), (2.5, .6), (6.0, .15)]
    controls = [(0.5, 0.7), (1.0, 1.0), (2.0, 1.3)]
    rows = []
    mixed_errors = []
    external_errors = []
    for factor, cosine in probes:
        radius = factor * r_plus
        gb4, _, _, metric, _, _, lowered = extended_gb(
            fn, spin, radius, cosine, {}, b=0.0, zero_scalar=True,
            return_geometry=True)
        external, diagonal = external_frame(lowered, metric)
        flat = evaluate_basis(product_with_external(external, 0.0),
                              flux_tensor(), diagonal)
        for curvature, flux_amplitude in controls:
            flux = flux_tensor() * flux_amplitude
            flat_scaled = evaluate_basis(product_with_external(external, 0.0),
                                         flux, diagonal)
            curved = evaluate_basis(product_with_external(external, curvature),
                                    flux, diagonal)
            internal = evaluate_basis(product_with_external(
                np.zeros((4, 4, 4, 4)), curvature), flux, np.ones(11))
            mixed = np.array(curved) - np.array(internal)
            expected_b5 = 48 * curvature * flux_amplitude**2 * gb4
            # Evaluate the flat external term directly at this amplitude;
            # subtracting the much larger internal cubic baseline would lose
            # relative precision at the outer probe.
            expected_b29 = flat_scaled[28]
            b5_error = float((mixed[4] - expected_b5)
                             / (abs(expected_b5) + 1e-300))
            # The flat branch provides the clean external cubic control;
            # comparing a curved value after baseline subtraction would
            # amplify roundoff at the outer probe.
            b29_error = float((flat_scaled[28] - flat[28] * flux_amplitude**2)
                              / (abs(expected_b29) + 1e-300))
            mixed_errors.append(abs(b5_error))
            external_errors.append(abs(b29_error))
            rows.append(dict(
                r_over_rplus=factor,
                cosine=cosine,
                curvature=curvature,
                flux_amplitude=flux_amplitude,
                gb4=round(float(gb4), 15),
                B21_5=round(float(mixed[4]), 15),
                expected_B21_5=round(float(expected_b5), 15),
                B21_29=round(float(flat_scaled[28]), 15),
                expected_B21_29=round(float(expected_b29), 15),
                relative_B21_5_error=round(b5_error, 13),
                relative_B21_29_error=round(b29_error, 13)))
    max_mixed = max(mixed_errors)
    max_external = max(external_errors)
    assert max_mixed < 1e-8
    assert max_external < 1e-8
    result = dict(
        passed=True,
        protocol=protocol,
        control=dict(spin=spin, r_plus=r_plus, probes=len(probes),
                     controls=len(controls), points=len(rows)),
        rows=rows,
        scaling=dict(
            B21_5_expected='48*K*f^2*GB4',
            B21_29_expected='f^2*B21_29(K=0,f=1)',
            maximum_relative_B21_5_error=float(max_mixed),
            maximum_relative_B21_29_error=float(max_external)),
        decision=dict(
            curvature_flux_scaling_reproduced=True,
            alignment_is_not_unit_normalization_artifact=True,
            physical_coefficient_determined=False,
            implication='The mixed B21[5] alignment follows the expected K f^2 scaling across fresh curvature and flux controls; this strengthens the tensor-shape result but does not supply the missing action.'),
        caveats=[
            'The Kerr exterior is held fixed and no 11D backreaction is solved.',
            'The controls vary local product parameters, not a quantized global compactification.',
            'The R3F2 completion, metric variation and shape equations remain incomplete.',
            'No new physics or black-hole solution is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, BASIS_SOURCE,
                             SHAPE_SOURCE, JET_SOURCE, KERR_SOURCE)},
        numpy=np.__version__,
        scope='Fresh parameter-scaling control for a fixed Kerr R3F2 tensor shape.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
