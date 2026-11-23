"""Matched complex/real production comparison and bounded coefficient timing."""
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from holographic_bulk_euclidean_kernel import precise_coefficients
from holographic_bulk_euclidean_closed_precision import closed_coefficients


def main():
    root = Path(__file__).resolve().parents[1]
    a_path = 'data/derived/holographic-bulk-collar-response-v1/report.json'
    b_path = 'data/derived/holographic-bulk-collar-response-refine-v1/report.json'
    a, b = (json.loads((root/p).read_text()) for p in (a_path, b_path))
    out = root/'data/derived/holographic-bulk-collar-response-compare-v1'
    out.mkdir(parents=True, exist_ok=False)
    pairs = list(zip(a['totals']['spatial'], b['totals']['matched']))
    errors = dict(tensor=max(float(np.linalg.norm(np.array(x['hTT_over_G'])-y['hTT_over_G'])/np.linalg.norm(y['hTT_over_G'])) for x, y in pairs),
                  trace=max(abs(x['psi_extra_over_G']/y['psi_extra_over_G']-1) for x, y in pairs))
    inputs = [100.+i*.013 for i in range(30)]
    precise_coefficients.cache_clear()
    start = time.monotonic()
    reference = np.array([precise_coefficients(x) for x in inputs])
    reference_seconds = time.monotonic()-start
    start = time.monotonic()
    elementary = np.array([closed_coefficients(x) for x in inputs])
    elementary_seconds = time.monotonic()-start
    coefficient_error = float(np.max(np.linalg.norm(reference-elementary, axis=1)/np.linalg.norm(reference, axis=1)))
    gates = dict(matched=all(v < 1e-10 for v in errors.values()), coefficients=coefficient_error < 1e-12)
    paths = [a_path, b_path, 'scripts/holographic_bulk_collar_response_compare.py',
             'scripts/holographic_bulk_euclidean_closed_precision.py',
             'tests/test_holographic_bulk_euclidean_closed_precision.py',
             'scripts/holographic_bulk_exterior_geodesic.py',
             'tests/test_holographic_bulk_exterior_geodesic.py']
    report = dict(matched_errors=errors, coefficient_error=coefficient_error,
                  timing=dict(reference_seconds=reference_seconds, elementary_seconds=elementary_seconds,
                              ratio=reference_seconds/elementary_seconds, samples=inputs), gates=gates,
                  thresholds=dict(matched=1e-10, coefficients=1e-12),
                  scope='Matched finite quadratures and sampled coefficient accuracy. Timing is one loaded-machine run, not a general speed guarantee. Elementary fallback not used in these production reports.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report), flush=True)
    if not all(gates.values()):
        raise SystemExit('Matched comparison failed; evidence retained.')


if __name__ == '__main__':
    main()
