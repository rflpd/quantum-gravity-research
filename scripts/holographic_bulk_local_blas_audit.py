"""Strict saved-array audit and explicitly post-run library inventory."""
import json
from pathlib import Path

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_exterior_fourier_response_replay import read_verified


def strict_difference(actual, reference, shape):
    a, b = np.asarray(actual), np.asarray(reference)
    if a.shape != shape or b.shape != shape or a.size == 0:
        raise ValueError('Require exact nonempty physical array shapes.')
    if not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)):
        raise ValueError('Require finite physical arrays.')
    absolute = float(np.linalg.norm(a-b))
    norm = float(np.linalg.norm(b))
    return dict(absolute=absolute, relative=absolute/norm if norm else None,
                passed=bool(np.allclose(a, b, rtol=2e-12, atol=2e-14)))


def loaded_binary_hashes():
    paths = {line.split()[-1] for line in Path('/proc/self/maps').read_text().splitlines()
             if len(line.split()) >= 6 and line.split()[-1].startswith('/')}
    return {p: sha256(Path(p)) for p in sorted(paths) if Path(p).is_file()}


def main():
    name = 'data/derived/holographic-bulk-local-blas-qualification-v1/report.json'
    path = ROOT/name
    report = json.loads(path.read_text())
    validate_hashes(ROOT, report['sha256'])
    validate_hashes(Path('/'), report['binary_sha256'])
    validate_hashes(path.parent, report['checkpoint_sha256'])
    _, _, rows = read_verified('data/derived/holographic-bulk-exterior-midpoint32-v1/report.json')
    reference = {r['job']['key']: r for r in rows}
    checks, seen = [], set()
    for artifact in report['checkpoint_sha256']:
        result = json.loads((path.parent/artifact).read_text())
        job, order = result['job'], result['order']
        key = job['key'], order
        if key in seen or order not in (24, 32) or job != reference[job['key']]['job']:
            raise ValueError('Duplicate, unexpected order or changed job.')
        seen.add(key)
        count = len(job['nodes'])
        expected = reference[job['key']]['results'][str(order)]
        dimensions = dict(tensor=(count, 3, 3), square=(count,), terms=(count, 3, 3))
        comparison = {k: strict_difference(result['actual'][k], expected[k], shape) for k, shape in dimensions.items()}
        checks.append(dict(key=job['key'], order=order, checks=comparison))
    expected_keys = set()
    for source in (48, 64):
        for observer in (0, 1):
            ordered = sorted((r for r in rows if r['job']['source'] == source and r['job']['point_index'] == observer),
                             key=lambda r: (r['job']['z'], r['job']['key']))
            expected_keys.update((r['job']['key'], o) for r in (ordered[0], ordered[-1]) for o in (24, 32))
    if seen != expected_keys:
        raise ValueError('Missing selected endpoint evaluation.')
    hashes = dict(report['sha256'])
    for item in (name, 'scripts/holographic_bulk_local_blas_audit.py', 'tests/test_holographic_bulk_local_blas_audit.py',
                 'docs/holographic_bulk_local_blas_review_20261015.md'):
        hashes[item] = sha256(ROOT/item)
    loaded_now = {p: sha256(Path(p)) for p in report['loaded_libraries']}
    passed = all(c['passed'] for row in checks for c in row['checks'].values())
    out = ROOT/'data/derived/holographic-bulk-local-blas-audit-v1'
    out.mkdir(parents=True, exist_ok=False)
    write_json(out/'report.json', dict(sha256=hashes, checks=checks, passed=passed,
               reported_library_postrun_sha256=loaded_now,
               scope='Strict shapes, finite arrays, selected coverage and saved comparisons verified. Library inventory is post-run, not proof of all dependency identities at execution. Future production must capture loaded_binary_hashes before and after work. No full-domain/backend-equivalence claim.'))
    print(json.dumps(dict(passed=passed, evaluations=len(checks), maximum_relative=max(c['relative'] for row in checks for c in row['checks'].values() if c['relative'] is not None))))
    if not passed:
        raise SystemExit('Strict backend comparison failed.')


if __name__ == '__main__':
    main()
