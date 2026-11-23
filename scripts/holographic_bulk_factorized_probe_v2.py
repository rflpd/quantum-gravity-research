"""Replayable experimental factorized probe, including timed and failed outputs."""
import argparse
import fcntl
import json
from pathlib import Path
import time
import traceback

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes, require_single_threads
from holographic_bulk_exterior_spatial_run import read_checkpoint, atomic_json
from holographic_bulk_exterior_spatial_guard import bind_binaries
from holographic_bulk_local_blas import LocalBlasExterior
from holographic_bulk_local_blas_audit import loaded_binary_hashes
from holographic_bulk_factorized_exterior import FactorizedExterior
from holographic_bulk_factorized_probe import compare, PRODUCTION
from holographic_bulk_spectral_factor_safe import finite_certificate


class Evidence:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=False)
        self.files, self.rows = {}, []
        self.phase = 'preflight'

    def json(self, name, value):
        self.files[name] = atomic_json(self.directory/name, value)

    def arrays(self, name, **values):
        # Raw arrays can retain NaN/Inf in a failed calculation without invalid JSON.
        with (self.directory/name).open('xb') as stream:
            np.savez(stream, **values)
        self.files[name] = sha256(self.directory/name)

    def fail(self, error):
        self.json('failure.json', dict(phase=self.phase, exception=type(error).__name__, message=str(error),
            traceback=traceback.format_exc(), completed_rows=self.rows, artifacts=dict(self.files),
            scope='Partial experiment only. Existing evidence must not be overwritten.'))


def measure(evidence, calc, job, order, expected, mode, repeat=None):
    number = len(evidence.rows)
    prefix = f'field-{number:02d}'
    evidence.phase = prefix+'-'+mode
    metadata = dict(job=job, order=order, mode=mode, repeat=repeat)
    evidence.json(prefix+'-start.json', metadata)
    start = time.perf_counter()
    tensor, square = calc.stress_points(job['z'], np.asarray(job['nodes'])[:, 1:])
    elapsed = time.perf_counter()-start
    raw = prefix+'-raw.npz'
    evidence.arrays(raw, tensor=tensor, square=square)
    factors_file, certificates, cert_seconds = None, [], 0.
    if isinstance(calc, FactorizedExterior):
        factors_file = prefix+'-factors.npz'
        p, pz = calc.cached_matrices
        fp, fz = calc.cached_factors
        evidence.arrays(factors_file, P=p, Pz=pz, P_left=fp.left, P_right=fp.right,
                        Pz_left=fz.left, Pz_right=fz.right)
    actual, checks = compare(job, tensor, square, expected)
    evidence.json(prefix+'-comparison.json', dict(actual=actual, checks=checks))
    if factors_file is not None:
        start = time.perf_counter()
        certificates = [finite_certificate(p, f.left, f.right) for p, f in
                        zip(calc.cached_matrices, calc.cached_factors, strict=True)]
        cert_seconds = time.perf_counter()-start
    result = dict(**metadata, seconds=elapsed, raw=raw, comparison=prefix+'-comparison.json',
                  factors=factors_file, rank=64 if factors_file else None, certificates=certificates,
                  certificate_seconds=cert_seconds, checks=checks,
                  source_mass=float(np.sum(calc.weights)), radial_normalization=calc.weight.normalization)
    evidence.json(prefix+'-result.json', result)
    evidence.rows.append(result)
    if not all(v['passed'] for v in checks.values()):
        raise ValueError('Physical comparison failed; output and checks retained.')
    if any(c['relative_bound_status'] != 'finite' or c['relative_frobenius_upper'] >= 1e-12 for c in certificates):
        raise ValueError('Finite matrix certificate quality failed; operands retained.')
    return result


def check_progress(manifest, progress):
    if progress['input_digest'] != digest(manifest) or progress['manifest_sha256'] != sha256(PRODUCTION/'manifest.json'):
        raise ValueError('Sealed progress envelope does not match manifest.')
    if progress['completed'] != len(progress['checkpoint_sha256']) or progress['total'] != len(manifest['jobs']):
        raise ValueError('Sealed progress counts differ.')


def experiment(library, evidence):
    manifest = json.loads((PRODUCTION/'manifest.json').read_text())
    progress = json.loads((PRODUCTION/'progress-0384.json').read_text())
    check_progress(manifest, progress)
    validate_hashes(ROOT, manifest['sha256'])
    validate_hashes(Path('/'), manifest['binary_sha256'])
    if str(Path(library).resolve()) != manifest['library']:
        raise ValueError('Library differs from qualified production.')
    validate_hashes(PRODUCTION, progress['checkpoint_sha256'])
    hashes = dict(manifest['sha256'])
    for name in ('scripts/holographic_bulk_factorized_exterior.py', 'scripts/holographic_bulk_factorized_probe.py',
                 'scripts/holographic_bulk_factorized_probe_v2.py', 'tests/test_holographic_bulk_factorized_exterior.py',
                 'tests/test_holographic_bulk_factorized_probe_v2.py',
                 'docs/holographic_bulk_factorized_probe_v2_protocol_20261015.md',
                 'docs/holographic_bulk_factorized_probe_review_20261015.md',
                 'scripts/holographic_bulk_spectral_factor_bound.py', 'scripts/holographic_bulk_spectral_factor_safe.py',
                 'scripts/holographic_bulk_exterior_spatial_guard.py',
                 'data/derived/holographic-bulk-exterior-spatial-run-v1/manifest.json',
                 'data/derived/holographic-bulk-exterior-spatial-run-v1/progress-0384.json'):
        hashes[name] = sha256(ROOT/name)
    records = []
    for name in ('holographic-bulk-local-blas-audit-v1', 'holographic-bulk-local-blas-qualification-v1'):
        file = f'data/derived/{name}/report.json'
        report = json.loads((ROOT/file).read_text())
        validate_hashes(ROOT, report['sha256'])
        if report['passed'] is not True:
            raise ValueError('Backend qualification failed.')
        records.append(report)
        hashes[file] = sha256(ROOT/file)
    jobs = {j['key']: j for j in manifest['jobs']}
    selected, reference_hashes = {}, {}
    for source in (48, 64):
        for observer in (0, 1):
            key = f'joint6-s{source}-{observer}-00-00'
            name = 'checkpoint-'+key+'.json'
            reference_hashes[name] = progress['checkpoint_sha256'][name]
            selected[source, observer] = read_checkpoint(PRODUCTION/name, jobs[key], digest(manifest), manifest['binary_sha256'], True)
    evidence.json('inputs.json', dict(sha256=hashes, reference_checkpoint_sha256=reference_hashes,
                                     manifest_sha256=sha256(PRODUCTION/'manifest.json')))
    before = None
    for source in (48, 64):
        for order in (24, 32):
            config = dict(library=library, source=source, order=order, cutoff=128., radial_order=36, transition=64)
            evidence.phase = f'construct-source{source}-order{order}'
            dense, fast = LocalBlasExterior(**config), FactorizedExterior(**config)
            for name in ('bx', 'by', 'weights', 'fy', 'k', 'q', 'wk', 'wq'):
                np.testing.assert_array_equal(getattr(dense, name), getattr(fast, name))
            if dense.weight.normalization != fast.weight.normalization:
                raise ValueError('Changed radial normalization.')
            if before is None:
                before = loaded_binary_hashes()
                bind_binaries(manifest, records[0], records[1], before)
                evidence.json('binaries-before.json', before)
            for observer in (0, 1):
                reference = selected[source, observer]
                fast.cached_depth = None
                measure(evidence, fast, reference['job'], order, reference['results'][str(order)], 'qualification-cold')
                print(f'Qualified source{source}/order{order}/observer{observer}', flush=True)
    reference = selected[64, 1]
    for repeat in range(3):
        modes = ('dense', 'factorized-cold', 'factorized-warm')
        for mode in modes[repeat:]+modes[:repeat]:
            if mode == 'factorized-cold':
                fast.cached_depth = None
            elif mode == 'factorized-warm':
                fast.multipliers(reference['job']['z'])
            measure(evidence, dense if mode == 'dense' else fast, reference['job'], 32,
                    reference['results']['32'], mode, repeat)
        print(f'Completed timing triple {repeat+1}/3', flush=True)
    evidence.phase = 'final-validation'
    after = loaded_binary_hashes()
    evidence.json('binaries-after.json', after)
    if before != after:
        raise ValueError('Loaded binary inventory changed.')
    validate_hashes(Path('/'), before)
    validate_hashes(ROOT, hashes)
    validate_hashes(PRODUCTION, reference_hashes)
    validate_hashes(evidence.directory, evidence.files)
    evidence.json('report.json', dict(sha256=hashes, reference_checkpoint_sha256=reference_hashes,
                  checkpoint_sha256=dict(evidence.files), rows=evidence.rows, passed=True,
                  scope='Eight selected physical comparisons and nine serial timed field outputs, with saved finite matrix operands and endpoint provenance. Cold includes multiplier/SVD; warm reuses one depth. Constructors, certificates and all evidence I/O excluded from field times. Not a rounded field/Green-response error certificate, robust32-worker throughput claim or production adoption.'))
    print(json.dumps(dict(passed=True, rows=len(evidence.rows), timings=[dict(mode=r['mode'], repeat=r['repeat'], seconds=r['seconds'])
                           for r in evidence.rows if r['repeat'] is not None])), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', required=True)
    args = parser.parse_args()
    require_single_threads()
    print('Waiting for shared production locks; corrected evidence-retention probe.', flush=True)
    with (PRODUCTION/'guard.lock').open('a') as guard, (PRODUCTION/'run.lock').open('a') as run:
        fcntl.flock(guard, fcntl.LOCK_SH)
        fcntl.flock(run, fcntl.LOCK_SH)
        evidence = Evidence(ROOT/'data/derived/holographic-bulk-factorized-probe-v2')
        try:
            experiment(args.library, evidence)
        except BaseException as exc:
            evidence.fail(exc)
            raise


if __name__ == '__main__':
    main()
