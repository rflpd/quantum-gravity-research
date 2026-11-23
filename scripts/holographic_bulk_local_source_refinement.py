"""Post-hoc full-source refinement at the diagnosed worst saved chunk."""
import argparse
import fcntl
import json
import time
import traceback
from pathlib import Path

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes, require_single_threads
from holographic_bulk_exterior_spatial_run import atomic_json, read_checkpoint
from holographic_bulk_exterior_spatial_guard import bind_binaries
from holographic_bulk_local_blas import LocalBlasExterior
from holographic_bulk_local_blas_audit import loaded_binary_hashes, strict_difference
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing
from holographic_bulk_euclidean_kernel_fast import contract
from holographic_bulk_spatial_partial_diagnostic import compare_results, require_same_geometry

PRODUCTION = ROOT/'data/derived/holographic-bulk-exterior-spatial-run-v1'


def retain_arrays(out, artifacts, name, tensor, square):
    with (out/name).open('xb') as stream:
        np.savez(stream, tensor=tensor, square=square)
    artifacts[name] = sha256(out/name)


def sampled_gate(comparison):
    values = [comparison[name]['relative'] for name in ('tensor', 'square', 'terms', 'chunk_sum')]
    values.append(comparison['absolute_node_change_over_chunk_sum'])
    return all(v is not None and np.isfinite(v) and v < 1e-3 for v in values)


def experiment(library, out, artifacts):
    def save(name, value):
        artifacts[name] = atomic_json(out/name, value)
    manifest = json.loads((PRODUCTION/'manifest.json').read_text())
    progress = json.loads((PRODUCTION/'progress-0544.json').read_text())
    token = digest(manifest)
    if progress['input_digest'] != token or progress['manifest_sha256'] != sha256(PRODUCTION/'manifest.json'):
        raise ValueError('Sealed inventory mismatch.')
    if str(Path(library).resolve()) != manifest['library']:
        raise ValueError('Unqualified library.')
    validate_hashes(ROOT, manifest['sha256'])
    validate_hashes(Path('/'), manifest['binary_sha256'])
    hashes = dict(manifest['sha256'])
    names = ('scripts/holographic_bulk_local_source_refinement.py',
             'tests/test_holographic_bulk_local_source_refinement.py',
             'scripts/holographic_bulk_spatial_partial_diagnostic.py',
             'tests/test_holographic_bulk_spatial_partial_diagnostic.py',
             'docs/holographic_bulk_local_source_refinement_protocol_20261015.md',
             'data/derived/holographic-bulk-spatial-partial-0544-v1/report.json',
             'data/derived/holographic-bulk-exterior-spatial-run-v1/manifest.json',
             'data/derived/holographic-bulk-exterior-spatial-run-v1/progress-0544.json')
    hashes.update({name: sha256(ROOT/name) for name in names})
    jobs = {j['key']: j for j in manifest['jobs']}
    fields, refs = {}, {}
    for source in (48, 64):
        key = f'joint6-s{source}-0-05-00'
        name = 'checkpoint-'+key+'.json'
        refs[name] = progress['checkpoint_sha256'][name]
        if sha256(PRODUCTION/name) != refs[name]:
            raise ValueError('Reference changed.')
        row = read_checkpoint(PRODUCTION/name, jobs[key], token, manifest['binary_sha256'], False)
        fields[source] = row['results']
    job = jobs['joint6-s64-0-05-00']
    require_same_geometry(jobs['joint6-s48-0-05-00'], job)
    records = []
    for name in ('holographic-bulk-local-blas-audit-v1', 'holographic-bulk-local-blas-qualification-v1'):
        path = ROOT/f'data/derived/{name}/report.json'
        report = json.loads(path.read_text())
        validate_hashes(ROOT, report['sha256'])
        if report['passed'] is not True:
            raise ValueError('Backend qualification failed.')
        hashes[str(path.relative_to(ROOT))] = sha256(path)
        records.append(report)
    save('inputs.json', dict(sha256=hashes, reference_checkpoint_sha256=refs, geometry=job))
    nodes, volumes = np.asarray(job['nodes']), np.asarray(job['volumes'])
    before = None
    for source in (80, 96):
        fields[source] = {}
        for order in (24, 32):
            config = dict(source=source, order=order, cutoff=128., radial_order=36, transition=64)
            calc = LocalBlasExterior(library=library, **config)
            if before is None:
                before = loaded_binary_hashes()
                bind_binaries(manifest, records[0], records[1], before)
                save('binaries-before.json', before)
            name = f'source{source}-order{order}'
            save(name+'-start.json', dict(source=source, order=order, geometry=job))
            start = time.perf_counter()
            tensor, square = calc.stress_points(job['z'], nodes[:, 1:])
            seconds = time.perf_counter()-start
            retain_arrays(out, artifacts, name+'-raw.npz', tensor, square)
            if tensor.shape != (len(nodes), 3, 3) or square.shape != (len(nodes),) or not np.all(np.isfinite(tensor)) or not np.all(np.isfinite(square)):
                raise ValueError('Malformed/nonfinite field output retained.')
            terms = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(job['point'], nodes, tensor)
            result = dict(tensor=tensor.tolist(), square=square.tolist(), terms=terms.tolist(),
                          source_mass=float(np.sum(calc.weights)), radial_normalization=calc.weight.normalization)
            save(name+'-field.json', result)
            reference = ExteriorFourierRing(**config)
            for key in ('bx', 'by', 'weights', 'fy', 'k', 'q', 'wk', 'wq'):
                np.testing.assert_array_equal(getattr(calc, key), getattr(reference, key))
            rt, rs = reference.stress_points(job['z'], nodes[:2, 1:])
            retain_arrays(out, artifacts, name+'-reference-raw.npz', rt, rs)
            checks = dict(tensor=strict_difference(tensor[:2], rt, (2, 3, 3)),
                          square=strict_difference(square[:2], rs, (2,)))
            save(name+'-reference.json', dict(tensor=rt.tolist(), square=rs.tolist(), checks=checks, field_seconds=seconds))
            if not all(value['passed'] for value in checks.values()):
                raise ValueError('Reference spot check failed.')
            fields[source][str(order)] = result
            print(f'Completed source{source}/order{order}', flush=True)
    source_changes = {f'{a}-{b}': compare_results(fields[a]['32'], fields[b]['32']) for a, b in ((48, 64), (64, 80), (80, 96))}
    fourier = {str(s): compare_results(fields[s]['24'], fields[s]['32']) for s in (80, 96)}
    after = loaded_binary_hashes()
    save('binaries-after.json', after)
    if before != after:
        raise ValueError('Loaded binary inventory changed.')
    validate_hashes(Path('/'), before)
    validate_hashes(ROOT, hashes)
    validate_hashes(PRODUCTION, refs)
    validate_hashes(out, artifacts)
    gates = {key: sampled_gate(value) for key, value in source_changes.items()}
    gates.update({'fourier-'+key: sampled_gate(value) for key, value in fourier.items()})
    save('report.json', dict(sha256=hashes, reference_checkpoint_sha256=refs, checkpoint_sha256=dict(artifacts),
                           source_changes=source_changes, fourier=fourier, sample_gates=gates, threshold=1e-3,
                           scope='Post-hoc sixteen-node source refinement, not uniform convergence, a continuum error bound or full entropy. Failed sample gates retained; production unchanged.'))
    print(json.dumps(dict(sample_gates=gates, source_changes=source_changes)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', required=True)
    args = parser.parse_args()
    require_single_threads()
    print('Waiting for shared production locks before local source check.', flush=True)
    with (PRODUCTION/'guard.lock').open('a') as guard, (PRODUCTION/'run.lock').open('a') as run:
        fcntl.flock(guard, fcntl.LOCK_SH)
        fcntl.flock(run, fcntl.LOCK_SH)
        out = ROOT/'data/derived/holographic-bulk-local-source-refinement-v1'
        out.mkdir(exist_ok=False)
        artifacts = {}
        try:
            experiment(args.library, out, artifacts)
        except BaseException as error:
            atomic_json(out/'failure.json', dict(exception=type(error).__name__, message=str(error),
                                                traceback=traceback.format_exc(), artifacts=artifacts))
            raise


if __name__ == '__main__':
    main()
