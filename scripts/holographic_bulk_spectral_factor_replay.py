"""Reconstruct finite spectral targets and replay stored residual enclosures."""
from fractions import Fraction
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing
from holographic_bulk_spectral_factor_bound import certificate, residual_interval

TARGET = 'data/derived/holographic-bulk-spectral-factor-bound-v1/report.json'
DEPTHS = (.4106592704278897, .8, 2., 7.351557289164234)


def main():
    path = ROOT/TARGET
    report = json.loads(path.read_text())
    validate_hashes(ROOT, report['sha256'])
    validate_hashes(path.parent, report['checkpoint_sha256'])
    expected = {(order, z, kind) for order in (24, 32) for z in DEPTHS for kind in ('P', 'Pz')}
    seen, outputs, matrices = set(), [], {}
    for order in (24, 32):
        calc = ExteriorFourierRing(source=2, order=order, cutoff=128., radial_order=36, transition=64)
        for z in DEPTHS:
            p, pz = calc.multipliers(z)
            matrices[order, z, 'P'] = p
            matrices[order, z, 'Pz'] = pz
    for row in report['rows']:
        key = row['order'], row['z'], row['matrix']
        if key not in expected or key in seen:
            raise ValueError('Unexpected or duplicate matrix case.')
        seen.add(key)
        filename = f"order{row['order']}-z{DEPTHS.index(row['z'])}-{row['matrix']}.npz"
        if row['artifact'] != filename or filename not in report['checkpoint_sha256'] or row['rank'] != 64:
            raise ValueError('Changed factor declaration.')
        with np.load(path.parent/filename, allow_pickle=False) as saved:
            matrix, left, right = saved['matrix'], saved['left'], saved['right']
        if list(matrix.shape) != row['shape'] or left.shape != (matrix.shape[0], 64) or right.shape != (64, matrix.shape[1]):
            raise ValueError('Changed matrix or factor shape.')
        np.testing.assert_array_equal(matrix, matrices[key])
        if certificate(matrix, left, right) != row['certificate']:
            raise ValueError('Residual certificate does not replay exactly.')
        low, high = residual_interval(matrix, left, right)
        entries = [(0, 0), (matrix.shape[0]//2, matrix.shape[1]//2), (matrix.shape[0]-1, matrix.shape[1]-1)]
        for i, j in entries:
            exact = Fraction(float(matrix[i, j]))-sum(Fraction(float(left[i, k]))*Fraction(float(right[k, j])) for k in range(64))
            if not Fraction(float(low[i, j])) <= exact <= Fraction(float(high[i, j])):
                raise ValueError('Exact rational residual escapes interval.')
        outputs.append(dict(order=key[0], z=key[1], matrix=key[2], regenerated_exact=True,
                            certificate_exact_replay=True, rational_entries=len(entries)))
    if seen != expected or len(report['checkpoint_sha256']) != 16:
        raise ValueError('Missing or extra factor artifacts.')
    hashes = dict(report['sha256'])
    for name in (TARGET, 'scripts/holographic_bulk_spectral_factor_replay.py'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    out = ROOT/'data/derived/holographic-bulk-spectral-factor-replay-v1'
    out.mkdir(parents=True, exist_ok=False)
    write_json(out/'report.json', dict(sha256=hashes, rows=outputs,
         scope='16 finite matrix targets regenerated, residual certificates exactly replayed, 48 entries checked against exact rational products. Not field/response or continuum certification.'))
    print(json.dumps(dict(cases=len(outputs), rational_entries=sum(r['rational_entries'] for r in outputs))), flush=True)


if __name__ == '__main__':
    main()
