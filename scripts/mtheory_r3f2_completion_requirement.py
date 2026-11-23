"""Quantify the minimum omitted shape source required by the partial R3F2 gate."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-completion-requirement-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_completion_requirement_protocol.json'
SHAPE_REPORT = ROOT / 'data/derived/mtheory-r3f2-gb-shape-match-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    shape = json.loads(SHAPE_REPORT.read_text())
    assert shape['passed']
    rows = shape['rows']
    b5 = np.array([row['mixed_B5'] for row in rows], dtype=float)
    b29 = np.array([row['mixed_B29'] for row in rows], dtype=float)
    c5_over_lambda = 7.0 / 144.0
    target = 10.0 * c5_over_lambda * b5
    known_design = np.column_stack((8.0 * b29, np.ones(len(rows))))
    solution, _, rank, singular = np.linalg.lstsq(known_design, target, rcond=None)
    known_projection = known_design @ solution
    required = target - known_projection
    orthogonal = known_design.T @ required
    relative_norm = float(np.linalg.norm(required) / np.linalg.norm(target))
    relative_max = float(np.max(np.abs(required)) / np.max(np.abs(target)))
    assert rank == 2
    assert relative_norm > 0.1 and relative_norm < 0.2
    assert float(np.max(np.abs(orthogonal))) < 1e-12
    probe_rows = []
    for row, target_value, known_value, required_value in zip(
            rows, target, known_projection, required):
        probe_rows.append(dict(
            r_over_rplus=row['r_over_rplus'],
            cosine=row['cosine'],
            target=float(target_value),
            known_projection=float(known_value),
            required_completion=float(required_value)))
    result = dict(
        passed=True,
        protocol=protocol,
        fixed_match=dict(c5_over_lambda='7/144 for K=f=1'),
        target_definition='10*(7/144)*B21[5]',
        known_basis='8*B21[29] + constant; B21[30] is proportional on this control',
        projection=dict(
            coefficient_B29=float(solution[0]),
            constant=float(solution[1]),
            rank=int(rank),
            singular_values=[float(value) for value in singular]),
        minimum_required_completion=dict(
            sign_convention='target - known_projection',
            l2_norm=float(np.linalg.norm(required)),
            max_abs=float(np.max(np.abs(required))),
            relative_l2_to_target=relative_norm,
            relative_max_to_target=relative_max,
            orthogonality_to_known_basis=[float(value) for value in orthogonal]),
        probes=probe_rows,
        decision=dict(
            missing_source_is_required=True,
            omitted_sector_identified=False,
            operator_or_coefficient_derived=False,
            implication='Any completion that closes this restricted shape equation must supply this signed probe-dependent source after the known cubic shape and constant pieces are projected out.'),
        caveats=[
            'The source is defined on one homogeneous S4/T3 control and nine Kerr probes.',
            'The least-squares projection is a diagnostic decomposition, not a physical separation of operators.',
            'The full 27-modulus compactification, flux backreaction and completed supersymmetric action remain open.',
            'No new physics, black-hole solution or theory of everything is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SHAPE_REPORT)},
        numpy=np.__version__,
        scope='Minimum omitted source-pattern ledger for the partial R3F2 shape gate.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
