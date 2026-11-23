"""Additional rational coefficient checks on nonzero source-weight legs."""
import json
from types import SimpleNamespace

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_factor_jet_audit import coefficient_oracle
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing


def positive_indices(weights):
    weights = np.asarray(weights)
    if weights.ndim != 1 or len(weights) % 2 or len(weights) < 4 or not np.all(np.isfinite(weights)) or np.any(weights < 0):
        raise ValueError('Require finite nonnegative duplicated cap weights.')
    half = len(weights)//2
    if not np.array_equal(weights[:half], weights[half:]):
        raise ValueError('Original reflected cap weights differ.')
    ranked = np.argsort(-weights[:half], kind='stable')
    first, second = int(ranked[0]), int(ranked[1])
    if weights[second] <= 0:
        raise ValueError('Require two positive-weight legs per cap.')
    return [first, first+half, second]


def main():
    name = 'data/derived/holographic-bulk-factor-jet-bound-v1/report.json'
    path = ROOT/name
    report = json.loads(path.read_text())
    validate_hashes(ROOT, report['sha256'])
    validate_hashes(path.parent, report['checkpoint_sha256'])
    rows = []
    for source in (48, 64):
        for order in (24, 32):
            calc = ExteriorFourierRing(source=source, order=order, cutoff=128., radial_order=36, transition=64)
            indices = positive_indices(calc.weights)
            # A read-only coefficient view, not a reduced state or field calculator.
            view = SimpleNamespace(**{k: getattr(calc, k) for k in ('pk', 'pq', 'wk', 'wq', 'ik', 'iq')},
                                   weights=calc.weights[indices], bx=calc.bx[indices], fy=calc.fy[indices])
            for number, point in enumerate(((.3, .4), (0., 0.))):
                artifact = f's{source}-order{order}-xy{number}.npz'
                with np.load(path.parent/artifact, allow_pickle=False) as saved:
                    np.testing.assert_array_equal(saved['weights'], calc.weights)
                    norms = saved['norms'][indices]
                count = coefficient_oracle(view, point, norms)
                rows.append(dict(source=source, order=order, point=list(point), indices=indices,
                                  selected_weights=calc.weights[indices].tolist(), exact_norm_checks=count))
    hashes = dict(report['sha256'])
    for item in (name, 'scripts/holographic_bulk_factor_positive_oracle.py',
                 'tests/test_holographic_bulk_factor_positive_oracle.py',
                 'scripts/holographic_bulk_factor_jet_audit.py'):
        hashes[item] = sha256(ROOT/item)
    validate_hashes(ROOT, hashes)
    out = ROOT/'data/derived/holographic-bulk-factor-positive-oracle-v1'
    out.mkdir(parents=True, exist_ok=False)
    write_json(out/'report.json', dict(sha256=hashes, rows=rows,
        scope='96 additional coefficient norm inequalities checked with rational sums at selected strictly positive-weight legs in both caps. Supplement to the zero-weight endpoint samples; not all coefficient rows regenerated. No source truncation or production change.'))
    print(json.dumps(dict(sets=len(rows), positive_weight_norm_checks=sum(r['exact_norm_checks'] for r in rows))), flush=True)


if __name__ == '__main__':
    main()
