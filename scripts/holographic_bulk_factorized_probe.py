"""Experimental physical checkpoint matches and serial ring timings, not adoption."""
import argparse
import fcntl
import json
from pathlib import Path
import time

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes, require_single_threads, write_json
from holographic_bulk_exterior_spatial_run import read_checkpoint
from holographic_bulk_exterior_spatial_guard import bind_binaries
from holographic_bulk_local_blas import LocalBlasExterior
from holographic_bulk_local_blas_audit import loaded_binary_hashes, strict_difference
from holographic_bulk_factorized_exterior import FactorizedExterior
from holographic_bulk_spectral_factor_safe import finite_certificate
from holographic_bulk_euclidean_kernel_fast import contract

PRODUCTION = ROOT/'data/derived/holographic-bulk-exterior-spatial-run-v1'


def compare(job, tensor, square, expected):
    nodes, volumes = np.asarray(job['nodes']), np.asarray(job['volumes'])
    terms = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(job['point'], nodes, tensor)
    count = len(nodes)
    actual = dict(tensor=tensor.tolist(), square=square.tolist(), terms=terms.tolist())
    checks = {k: strict_difference(actual[k], expected[k], shape) for k, shape in
              dict(tensor=(count, 3, 3), square=(count,), terms=(count, 3, 3)).items()}
    return actual, checks


def experiment(library):
    manifest = json.loads((PRODUCTION/'manifest.json').read_text())
    validate_hashes(ROOT, manifest['sha256'])
    validate_hashes(Path('/'), manifest['binary_sha256'])
    if str(Path(library).resolve()) != manifest['library']:
        raise ValueError('Experimental library differs from qualified production library.')
    progress = json.loads((PRODUCTION/'progress-0384.json').read_text())
    validate_hashes(PRODUCTION, progress['checkpoint_sha256'])
    hashes = dict(manifest['sha256'])
    for name in ('scripts/holographic_bulk_factorized_exterior.py', 'scripts/holographic_bulk_factorized_probe.py',
                 'tests/test_holographic_bulk_factorized_exterior.py',
                 'docs/holographic_bulk_factorized_probe_protocol_20261015.md',
                 'scripts/holographic_bulk_spectral_factor_bound.py', 'scripts/holographic_bulk_spectral_factor_safe.py',
                 'scripts/holographic_bulk_exterior_spatial_guard.py',
                 'data/derived/holographic-bulk-exterior-spatial-run-v1/manifest.json',
                 'data/derived/holographic-bulk-exterior-spatial-run-v1/progress-0384.json'):
        hashes[name] = sha256(ROOT/name)
    audit_name = 'data/derived/holographic-bulk-local-blas-audit-v1/report.json'
    qualification_name = 'data/derived/holographic-bulk-local-blas-qualification-v1/report.json'
    audit, qualification = [json.loads((ROOT/n).read_text()) for n in (audit_name, qualification_name)]
    for name, report in ((audit_name, audit), (qualification_name, qualification)):
        validate_hashes(ROOT, report['sha256'])
        if report['passed'] is not True:
            raise ValueError('Missing backend qualification.')
        hashes[name] = sha256(ROOT/name)
    cases = {j['key']: j for j in manifest['jobs']}
    output = ROOT/'data/derived/holographic-bulk-factorized-probe-v1'
    output.mkdir(parents=True, exist_ok=False)
    rows, artifacts, timings = [], {}, []
    binary_before = None
    for source in (48, 64):
        for order in (24, 32):
            config = dict(library=library, source=source, order=order, cutoff=128., radial_order=36, transition=64)
            fast, dense = FactorizedExterior(**config), LocalBlasExterior(**config)
            for name in ('bx', 'by', 'weights', 'fy', 'k', 'q', 'wk', 'wq'):
                np.testing.assert_array_equal(getattr(fast, name), getattr(dense, name))
            if fast.weight.normalization != dense.weight.normalization:
                raise ValueError('Changed radial normalization.')
            if binary_before is None:
                binary_before = loaded_binary_hashes()
                bind_binaries(manifest, audit, qualification, binary_before)
            for observer in (0, 1):
                key = f'joint6-s{source}-{observer}-00-00'
                filename = 'checkpoint-'+key+'.json'
                if filename not in progress['checkpoint_sha256']:
                    raise ValueError('Selected physical checkpoint not sealed in progress384.')
                reference = read_checkpoint(PRODUCTION/filename, cases[key], digest(manifest), manifest['binary_sha256'], True)
                job = reference['job']
                xy = np.asarray(job['nodes'])[:, 1:]
                start = time.perf_counter()
                tensor, square = fast.stress_points(job['z'], xy)
                seconds = time.perf_counter()-start
                actual, checks = compare(job, tensor, square, reference['results'][str(order)])
                certificates = []
                start = time.perf_counter()
                for matrix, factors in zip(fast.cached_matrices, fast.cached_factors, strict=True):
                    certificates.append(finite_certificate(matrix, factors.left, factors.right))
                cert_seconds = time.perf_counter()-start
                name = key+f'-order{order}.json'
                artifacts[name] = write_json(output/name, dict(job=job, order=order, actual=actual, checks=checks,
                                                              certificates=certificates))
                rows.append(dict(key=key, order=order, cold_field_seconds=seconds,
                                 certificate_seconds=cert_seconds, checks=checks, certificates=certificates))
                print(f'Physical factorized comparison {len(rows)}/8', flush=True)
                if source == 64 and order == 32 and observer == 1:
                    for repeat in range(3):
                        measured = {}
                        modes = ('dense', 'factorized_cold', 'factorized_warm')
                        # Rotate the starting mode; warm is explicitly primed if necessary.
                        modes = modes[repeat:]+modes[:repeat]
                        for mode in modes:
                            if mode == 'factorized_cold':
                                fast.cached_depth = None
                            elif mode == 'factorized_warm':
                                fast.multipliers(job['z'])
                            calc = dense if mode == 'dense' else fast
                            start = time.perf_counter()
                            t, s = calc.stress_points(job['z'], xy)
                            measured[mode] = time.perf_counter()-start
                            _, test = compare(job, t, s, reference['results'][str(order)])
                            if not all(v['passed'] for v in test.values()):
                                raise ValueError('Timed physical checkpoint mismatch.')
                        timings.append(dict(repeat=repeat, key=key, seconds=measured))
    if loaded_binary_hashes() != binary_before:
        raise ValueError('Loaded binary inventory changed during experiment.')
    validate_hashes(Path('/'), binary_before)
    validate_hashes(ROOT, hashes)
    validate_hashes(output, artifacts)
    passed = all(c['passed'] for row in rows for c in row['checks'].values())
    write_json(output/'report.json', dict(sha256=hashes, checkpoint_sha256=artifacts, binary_sha256=binary_before,
               rows=rows, timings=timings, passed=passed,
               scope='Experimental rank64 field evaluator. Eight physical checkpoint/order comparisons and three timing triples at one ring, dense production excluded by shared locks. Cold field timing includes multiplier construction and SVD; warm reuses one depth. Constructor and certificate costs excluded from triples; certificate costs recorded separately. No rounded implementation error certificate, Green/integrated metric bound, 32-worker throughput guarantee or production adoption.'))
    print(json.dumps(dict(passed=passed, timings=timings)), flush=True)
    if not passed:
        raise SystemExit('Factorized probe failed; evidence retained.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', required=True)
    args = parser.parse_args()
    require_single_threads()
    print('Waiting for shared production locks before serial experimental timings.', flush=True)
    with (PRODUCTION/'guard.lock').open('a') as guard, (PRODUCTION/'run.lock').open('a') as run:
        fcntl.flock(guard, fcntl.LOCK_SH)
        fcntl.flock(run, fcntl.LOCK_SH)
        experiment(args.library)


if __name__ == '__main__':
    main()
