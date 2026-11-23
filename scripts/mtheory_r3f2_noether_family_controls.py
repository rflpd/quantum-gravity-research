"""Apply Hyakutake's sourced linear-in-F coefficient relations to Kerr shapes."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-noether-family-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_noether_family_protocol.json'
SHAPE_REPORT = ROOT / 'data/derived/mtheory-r3f2-gb-shape-match-v1/report.json'


COEFFICIENT_RELATIONS = {
    1: '-b6/4 + b10/16 - b11/8 - b13 - b22/8 - b23/8 - b24/8 - b25/8 + 3*b28/8 + 9*b30/2',
    2: '-68*b/3 - b6/2 - b7/2 - b9/4 - 3*b10/8 - b11/4 - b21/8 + b22/2 + b23/2 + b24/2 + b25/4 - 3*b28/2 - 30*b30',
    3: '68*b/3 + b7 + b8 + b10/2 - b16 - b17 - b18 - b19 - b21/4 - b22/2 - b23/2 - b24/2 - b25/2 + 3*b28/2 + 30*b30',
    4: 'b4',
    5: 'b5',
    6: 'b6',
    7: 'b7',
    8: 'b8',
    9: 'b9',
    10: 'b10',
    11: 'b11',
    12: 'b19 - 6*b26 - 36*b30',
    13: 'b13',
    14: 'b22/2 + b23/4 + b24/4 - 3*b27/4 - 3*b28/2',
    15: '-b22 - b23 - b24 - b25 + 3*b28 + 36*b30',
    16: 'b16',
    17: 'b17',
    18: 'b18',
    19: 'b19',
    20: '-32*b/3 + 2*b22 + 2*b23 - 6*b28 - 48*b30',
    21: 'b21',
    22: 'b22',
    23: 'b23',
    24: 'b24',
    25: 'b25',
    26: 'b26',
    27: 'b27',
    28: 'b28',
    29: '-b30/2',
    30: 'b30',
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    shape = json.loads(SHAPE_REPORT.read_text())
    assert shape['passed']
    assert set(COEFFICIENT_RELATIONS) == set(range(1, 31))
    rows = shape['rows']
    flat_b29 = np.array([row['flat_B29'] for row in rows], dtype=float)
    flat_b30 = np.array([row['flat_B30'] for row in rows], dtype=float)
    mixed_b5 = np.array([row['mixed_B5'] for row in rows], dtype=float)
    mixed_b29 = np.array([row['mixed_B29'] for row in rows], dtype=float)
    mixed_b30 = np.array([row['mixed_B30'] for row in rows], dtype=float)

    flat_sourced_combination = -0.5 * flat_b29 + flat_b30
    mixed_sourced_combination = -0.5 * mixed_b29 + mixed_b30
    flat_family_matrix = np.column_stack((flat_sourced_combination,))
    curved_family_matrix = np.column_stack((mixed_sourced_combination,
                                             mixed_b5))
    flat_max = float(np.max(np.abs(flat_sourced_combination)))
    curved_max = float(np.max(np.abs(mixed_sourced_combination)))
    mixed_b5_norm = float(np.linalg.norm(mixed_b5))
    flat_rank = 0 if flat_max < 1e-12 else int(
        np.linalg.matrix_rank(flat_family_matrix))
    curved_rank = int(np.linalg.matrix_rank(
        curved_family_matrix[:, [1]])) if curved_max < 1e-12 else int(
            np.linalg.matrix_rank(curved_family_matrix))
    assert flat_max < 1e-12
    assert curved_max < 1e-12
    assert flat_rank == 0
    assert curved_rank == 1
    assert mixed_b5_norm > 0

    result = dict(
        passed=True,
        protocol=protocol,
        sourced_coefficient_family={
            'relations': {f'B21[{index}]': relation
                          for index, relation in COEFFICIENT_RELATIONS.items()},
            'external_relations_used': protocol['sourced_relations_used'],
            'completion_status': 'linear-in-F Noether constraints only; O(F^2) and DF cancellation incomplete'},
        controls=dict(
            points=len(rows),
            flat_branch='Kerr x T7',
            curved_branch='Kerr x S4 x T3 with internal-only baseline subtracted'),
        flat_branch=dict(
            sourced_combination='-0.5*B21[29] + B21[30]',
            rank=flat_rank,
            maximum_absolute_source=flat_max,
            decision='cancels within the sourced coefficient family'),
        curved_branch=dict(
            sourced_fixed_combination='-0.5*B21[29] + B21[30]',
            maximum_absolute_fixed_combination=curved_max,
            family_rank=curved_rank,
            remaining_external_direction='b5*B21[5]',
            B21_5_norm=mixed_b5_norm,
            decision='only the B21[5] direction remains in the sourced partial family'),
        decision=dict(
            provenance_constrained_flat_R3F2_shape_cancels=True,
            provenance_constrained_B29_rescue_unavailable=True,
            curved_partial_family_rank_one=True,
            complete_action_derived=False,
            implication='The earlier over-permissive fit using an independent B21[29] shape is not available within Hyakutake\'s sourced linear-in-F coefficient family. On the curved control, the remaining partial external source is the free b5 B21[5] direction; the missing O(F^2), DF and metric-variation completion remains decisive.'),
        caveats=[
            'The coefficient relations are from the linear-in-F Noether analysis and do not complete the action.',
            'The Kerr rows are fixed-background shape probes, not solutions of the corrected 11D equations.',
            'Field redefinitions, higher-point amplitudes, flux quantization and global compactification remain open.',
            'No new physics, black-hole solution or theory of everything is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SHAPE_REPORT)},
        numpy=np.__version__,
        scope='Sourced linear-in-F Noether coefficient-family gate for the partial R3F2 Kerr shape control.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
