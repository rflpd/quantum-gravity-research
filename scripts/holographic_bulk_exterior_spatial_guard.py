"""Supplement frozen production with qualification binding and exact contraction replay."""
import argparse
import fcntl
import json
from pathlib import Path
import time

import numpy as np

import holographic_bulk_exterior_spatial_run as runner
from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes
from holographic_bulk_local_blas import LocalBlas
from holographic_bulk_local_blas_audit import loaded_binary_hashes
from holographic_bulk_exterior_midpoint32 import prerequisites, aggregate
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_angular_union import combine
from holographic_bulk_exterior_source_extension import assemble
from holographic_bulk_exterior_spatial_preflight import match_baseline
from holographic_bulk_euclidean_kernel_fast import contract

OUT = ROOT/'data/derived/holographic-bulk-exterior-spatial-run-v1'
AUDIT = 'data/derived/holographic-bulk-local-blas-audit-v1/report.json'
QUALIFICATION = 'data/derived/holographic-bulk-local-blas-qualification-v1/report.json'


def bind_binaries(manifest, audit, qualification, current):
    library = manifest['library']
    approved = qualification['binary_sha256']
    required = audit['reported_library_postrun_sha256']
    if library not in approved or manifest['binary_sha256'].get(library) != approved[library]:
        raise ValueError('Selected library is not bound to the qualified binary.')
    if not required or not any('/atlas/' in p and 'libblas' in p for p in required):
        raise ValueError('Missing recorded ATLAS reference identity.')
    for path, checksum in required.items():
        if manifest['binary_sha256'].get(path) != checksum or current.get(path) != checksum:
            raise ValueError('Production or current runtime differs from the accepted runtime inventory.')
    if current.get(library) != approved[library]:
        raise ValueError('Qualified local backend not actually loaded.')
    return dict(selected_library=library, selected_sha256=approved[library], required=required,
                scope='Binding to qualification and explicitly post-run audit identities, not retroactive pre-run provenance.')


def replay_terms(row):
    job = row['job']
    nodes, volumes = np.asarray(job['nodes']), np.asarray(job['volumes'])
    for order in ('24', '32'):
        result = row['results'][order]
        expected = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(job['point'], nodes, np.asarray(result['tensor']))
        actual = np.asarray(result['terms'])
        if actual.shape != expected.shape or not np.all(np.isfinite(expected)) or not np.array_equal(actual, expected):
            raise ValueError('Saved tensor-to-response contraction fails exact replay.')


def verify_baseline():
    _, aligned32 = prerequisites()
    report, manifest, rows = read_verified(runner.TARGET)
    if report['input_digest'] != digest(manifest) or report['sha256'] != manifest['sha256']:
        raise ValueError('Baseline manifest envelope differs.')
    replay = aggregate(rows, manifest['jobs'], aligned32)
    if json.loads(json.dumps(replay)) != {k: report[k] for k in replay} or not all(report['gates'].values()):
        raise ValueError('Baseline aggregate fails replay or acceptance.')
    midpoint32, _ = assemble(rows, manifest['jobs'])
    errors = {f'{s}-{i}': match_baseline(combine([aligned32[s, i], midpoint32[s, i]], [.5, .5], 64))
              for s in (48, 64) for i in (0, 1)}
    return dict(report_sha256=sha256(ROOT/runner.TARGET), exact_replay=True, geometry_errors=errors,
                inputs=len(report['sha256']), checkpoints=len(rows))


def audit_checkpoints(manifest):
    token = digest(manifest)
    expected = {j['key']: j for j in manifest['jobs']}
    spots, receipts = set(manifest['reference_spots']), {}
    reference_max = 0.
    spot_count = 0
    for path in sorted(OUT.glob('checkpoint-*.json')):
        key = path.name[len('checkpoint-'):-5]
        if key not in expected:
            raise ValueError('Unexpected checkpoint.')
        row = runner.read_checkpoint(path, expected[key], token, manifest['binary_sha256'], key in spots)
        replay_terms(row)
        if key in spots:
            spot_count += 1
            for value in row['reference_checks'].values():
                for check in value.values():
                    if check['relative'] is not None:
                        reference_max = max(reference_max, check['relative'])
        receipts[path.name] = sha256(path)
    return dict(completed=len(receipts), reference_chunks=spot_count, reference_max_relative=reference_max,
                checkpoint_sha256=receipts, contractions_exact=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', required=True)
    parser.add_argument('--resume', required=True, action='store_true')
    parser.add_argument('--max-new-jobs', type=int, default=32)
    args = parser.parse_args()
    with (OUT/'guard.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        manifest = json.loads((OUT/'manifest.json').read_text())
        validate_hashes(ROOT, manifest['sha256'])
        validate_hashes(Path('/'), manifest['binary_sha256'])
        if str(Path(args.library).resolve()) != manifest['library']:
            raise ValueError('Guard backend differs from frozen manifest.')
        audit = json.loads((ROOT/AUDIT).read_text())
        qualification = json.loads((ROOT/QUALIFICATION).read_text())
        for report in (audit, qualification):
            validate_hashes(ROOT, report['sha256'])
            if report['passed'] is not True:
                raise ValueError('Backend qualification/audit failed.')
        validate_hashes(Path('/'), qualification['binary_sha256'])
        validate_hashes(Path('/'), audit['reported_library_postrun_sha256'])
        LocalBlas(args.library).product(np.ones((1, 1)), np.ones((1, 1)))
        binaries = loaded_binary_hashes()
        binding = bind_binaries(manifest, audit, qualification, binaries)
        baseline = verify_baseline()
        before = audit_checkpoints(manifest)
        hashes = {name: sha256(ROOT/name) for name in (AUDIT, QUALIFICATION,
            'scripts/holographic_bulk_exterior_spatial_guard.py',
            'tests/test_holographic_bulk_exterior_spatial_guard.py',
            'docs/holographic_bulk_exterior_spatial_run_review_20261015.md')}
        receipt = dict(sha256=hashes, manifest_sha256=sha256(OUT/'manifest.json'),
                       binary_binding=binding, loaded_binary_sha256=binaries, baseline=baseline,
                       checkpoint_audit=before, requested_new_jobs=args.max_new_jobs)
        name = f'guard-{time.time_ns()}'
        before_hash = runner.atomic_json(OUT/(name+'-before.json'), receipt)
        error = None
        try:
            runner.main()
        except SystemExit as exc:
            error = exc
        validate_hashes(ROOT, hashes)
        validate_hashes(Path('/'), binaries)
        after = audit_checkpoints(manifest)
        runner.atomic_json(OUT/(name+'-after.json'), dict(before_sha256=before_hash, checkpoint_audit=after,
                           runner_exit=None if error is None else str(error), scope='Supplemental validation; partial inventory is not physical convergence.'))
        print(json.dumps(dict(completed=after['completed'], reference_chunks=after['reference_chunks'],
                              reference_max_relative=after['reference_max_relative'], contractions_exact=True)), flush=True)
        if error is not None:
            raise error


if __name__ == '__main__':
    main()
