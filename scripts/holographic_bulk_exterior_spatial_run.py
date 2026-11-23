"""Restartable full crossed spatial study; partial batches are not convergence."""
import argparse
import ast
from concurrent.futures import ProcessPoolExecutor, as_completed
import fcntl
from functools import lru_cache
import json
import os
from pathlib import Path
import tempfile

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes, require_single_threads
from holographic_bulk_exterior_spatial_preflight import make_jobs, validate_geometry, match_baseline
from holographic_bulk_local_blas import LocalBlas, LocalBlasExterior
from holographic_bulk_local_blas_audit import strict_difference, loaded_binary_hashes
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing
from holographic_bulk_exterior_fourier_response_control import relative
from holographic_bulk_euclidean_kernel_fast import contract
from holographic_bulk_exterior_source_extension import assemble, environment
from holographic_bulk_exterior_midpoint32 import prerequisites
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_angular_union import combine
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid

PREFLIGHT = 'data/derived/holographic-bulk-exterior-spatial-preflight-v1'
TARGET = 'data/derived/holographic-bulk-exterior-midpoint32-v1/report.json'
CASES = ('radial6', 'polar6', 'joint6')
LIBRARY = None
INITIAL_BINARIES = None


def atomic_json(path, value):
    """Publish an immutable complete checkpoint, never replace existing evidence."""
    path = Path(path)
    fd, temporary = tempfile.mkstemp(prefix='.'+path.name+'-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as stream:
            json.dump(value, stream, indent=2, sort_keys=True, allow_nan=False)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, path)
        directory = os.open(path.parent, os.O_DIRECTORY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        os.unlink(temporary)
    return sha256(path)


def local_dependencies():
    pending, found = [Path(__file__).resolve()], set()
    while pending:
        path = pending.pop()
        if path in found:
            continue
        found.add(path)
        for node in ast.walk(ast.parse(path.read_text())):
            modules = ([node.module] if isinstance(node, ast.ImportFrom) else
                       [a.name for a in node.names] if isinstance(node, ast.Import) else [])
            for module in modules:
                if module:
                    candidate = ROOT/'scripts'/(module.split('.')[0]+'.py')
                    if candidate.is_file():
                        pending.append(candidate)
    return {str(p.relative_to(ROOT)): sha256(p) for p in sorted(found)}


def initialize_worker(library, binaries):
    global LIBRARY, INITIAL_BINARIES
    require_single_threads()
    LIBRARY = library
    LocalBlas(library).product(np.ones((1, 1)), np.ones((1, 1)))
    validate_hashes(Path('/'), binaries)
    INITIAL_BINARIES = loaded_binary_hashes()
    if any(INITIAL_BINARIES.get(k) != v for k, v in binaries.items()):
        raise ValueError('Worker lost or changed parent loaded binary.')


@lru_cache(maxsize=2)
def calculator(source, order):
    return LocalBlasExterior(library=LIBRARY, source=source, order=order,
                             cutoff=128., radial_order=36, transition=64)


def calculate(job, token, spot):
    require_single_threads()
    validate_hashes(Path('/'), INITIAL_BINARIES)
    nodes, volumes = np.asarray(job['nodes']), np.asarray(job['volumes'])
    results, checks, reference_results = {}, {}, {}
    before = loaded_binary_hashes()
    for order in (24, 32):
        calc = calculator(job['source'], order)
        tensor, square = calc.stress_points(job['z'], nodes[:, 1:])
        terms = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(job['point'], nodes, tensor)
        count = len(nodes)
        for a, shape in ((tensor, (count, 3, 3)), (square, (count,)), (terms, (count, 3, 3))):
            if a.shape != shape or not np.all(np.isfinite(a)):
                raise ValueError('Malformed or nonfinite physical output.')
        results[str(order)] = dict(tensor=tensor.tolist(), square=square.tolist(), terms=terms.tolist(),
                                  radial_normalization=calc.weight.normalization,
                                  source_mass=float(np.sum(calc.weights)))
        if spot:
            reference = ExteriorFourierRing(source=job['source'], order=order, cutoff=128., radial_order=36, transition=64)
            for name in ('bx', 'by', 'weights', 'fy', 'k', 'q', 'wk', 'wq'):
                np.testing.assert_array_equal(getattr(calc, name), getattr(reference, name))
            rt, rs = reference.stress_points(job['z'], nodes[:2, 1:])
            reference_results[str(order)] = dict(tensor=rt.tolist(), square=rs.tolist())
            checks[str(order)] = dict(tensor=strict_difference(tensor[:2], rt, (2, 3, 3)),
                                      square=strict_difference(square[:2], rs, (2,)))
            if not all(c['passed'] for c in checks[str(order)].values()):
                raise ValueError('Reference spot check failed.')
    after = loaded_binary_hashes()
    if before != after:
        raise ValueError('Loaded binary set or contents changed during calculation.')
    validate_hashes(Path('/'), INITIAL_BINARIES)
    return dict(job=job, input_digest=token, results=results, reference_checks=checks, reference_results=reference_results,
                worker_pid=os.getpid(), binary_before=before, binary_after_digest=digest(after))


def verify_row(row, job, token, binaries, spot):
    if row.get('job') != job or row.get('input_digest') != token:
        raise ValueError('Checkpoint job or input identity changed.')
    before = row.get('binary_before', {})
    if row.get('binary_after_digest') != digest(before) or any(before.get(k) != v for k, v in binaries.items()):
        raise ValueError('Checkpoint binary identity changed.')
    validate_hashes(Path('/'), before)
    count = len(job['nodes'])
    if set(row['results']) != {'24', '32'}:
        raise ValueError('Missing or unexpected Fourier order.')
    for result in row['results'].values():
        if result['radial_normalization'] != CollarWeight(.04, .4, 36).normalization or not np.isclose(
                result['source_mass'], 2*np.sum(source_grid(job['source'], 2*job['source'])[2]), rtol=1e-14, atol=0):
            raise ValueError('Checkpoint state normalization changed.')
        for name, shape in dict(tensor=(count, 3, 3), square=(count,), terms=(count, 3, 3)).items():
            value = np.asarray(result[name])
            if value.shape != shape or not np.all(np.isfinite(value)):
                raise ValueError('Malformed checkpoint arrays.')
    checks = row.get('reference_checks', {})
    if spot and (set(checks) != {'24', '32'} or any(set(v) != {'tensor', 'square'} or
            any(c.get('passed') is not True for c in v.values()) for v in checks.values())):
        raise ValueError('Missing or failed required reference spot check.')
    if not spot and checks:
        raise ValueError('Unexpected reference-check declaration.')
    references = row.get('reference_results', {})
    if set(references) != ({'24', '32'} if spot else set()):
        raise ValueError('Missing or unexpected reference arrays.')
    if spot:
        for order in ('24', '32'):
            replay = {name: strict_difference(np.asarray(row['results'][order][name])[:2], references[order][name], shape)
                      for name, shape in dict(tensor=(2, 3, 3), square=(2,)).items()}
            if replay != checks[order]:
                raise ValueError('Reference comparison fails exact replay.')


def read_checkpoint(path, job, token, binaries, spot):
    receipt = json.loads(Path(path).read_text())
    if digest(receipt['payload']) != receipt['payload_sha256']:
        raise ValueError('Checkpoint payload digest mismatch.')
    row = receipt['payload']
    verify_row(row, job, token, binaries, spot)
    return row


def schedule(jobs):
    groups = {}
    for job in jobs:
        groups.setdefault((job['case'], job['source'], job['point_index']), []).append(job)
    ordered = [sorted(v, key=lambda j: j['key']) for _, v in sorted(groups.items())]
    return [group[i] for i in range(max(map(len, ordered))) for group in ordered if i < len(group)]


def compact_compare(a, b):
    if any(not np.array_equal(a[k], b[k]) for k in ('nodes', 'volumes', 'point')):
        raise ValueError('Source or momentum comparison geometry changed.')
    x, y = a['arrays']['32']['terms'], b['arrays']['32']['terms']
    total = np.linalg.norm(y.sum(axis=0))
    absolute = float(np.linalg.norm(x-y, axis=(1, 2)).sum())
    return dict(integrated=relative(x.sum(axis=0), y.sum(axis=0)), absolute_node_change_sum=absolute,
                absolute_node_change_over_total=float(absolute/total) if total else None)


def aggregate(rows, jobs, baseline):
    values, totals = {'baseline': baseline}, {}
    for case in CASES:
        subset = [r for r in rows if r['job']['case'] == case]
        values[case], totals[case] = assemble(subset, [j for j in jobs if j['case'] == case])
        for value in values[case].values():
            validate_geometry(value['point'], case, value['nodes'], value['volumes'])
    for value in baseline.values():
        match_baseline(value)
    sums = {case: {key: v['arrays']['32']['terms'].sum(axis=0) for key, v in vals.items()}
            for case, vals in values.items()}
    source, momentum, spatial, mixed, interaction = {}, {}, [], [], []
    pairs = [('baseline', c) for c in CASES]+[('radial6', 'joint6'), ('polar6', 'joint6')]
    for case in CASES:
        source[case] = [compact_compare(values[case][48, i], values[case][64, i]) for i in (0, 1)]
        momentum[case] = []
        for key, value in values[case].items():
            lower = dict(value, arrays={'32': value['arrays']['24']})
            momentum[case].append(dict(source=key[0], observer=key[1], change=compact_compare(lower, value)))
    for low, high in pairs:
        for observer in (0, 1):
            for src in (48, 64):
                spatial.append(dict(low=low, high=high, source=src, observer=observer,
                                    change=relative(sums[low][src, observer], sums[high][src, observer])))
            delta = ((sums[high][64, observer]-sums[high][48, observer])-
                     (sums[low][64, observer]-sums[low][48, observer]))
            mixed.append(dict(low=low, high=high, observer=observer,
                              change=relative(sums[high][64, observer]-delta, sums[high][64, observer])))
    for key, joint in sums['joint6'].items():
        delta = joint-sums['radial6'][key]-sums['polar6'][key]+sums['baseline'][key]
        interaction.append(dict(source=key[0], observer=key[1], tensor=delta.tolist(), change=relative(joint-delta, joint)))
    def passes(numbers):
        return bool(numbers) and all(x is not None and np.isfinite(x) and x < 1e-3 for x in numbers)
    gates = dict(spatial=passes([v['change']['relative'] for v in spatial]),
                 mixed=passes([v['change']['relative'] for v in mixed]),
                 radial_polar_interaction=passes([v['change']['relative'] for v in interaction]))
    for case in CASES:
        gates[case+'_source'] = passes([v['integrated']['relative'] for v in source[case]])
        gates[case+'_source_absolute_node'] = passes([v['absolute_node_change_over_total'] for v in source[case]])
        gates[case+'_momentum'] = passes([v['change']['integrated']['relative'] for v in momentum[case]])
        gates[case+'_momentum_absolute_node'] = passes([v['change']['absolute_node_change_over_total'] for v in momentum[case]])
    return dict(totals=totals, source_changes=source, momentum=momentum, spatial=spatial,
                mixed=mixed, interaction=interaction, gates=gates, threshold=1e-3)


def setup(library):
    preflight = json.loads((ROOT/PREFLIGHT/'report.json').read_text())
    validate_hashes(ROOT, preflight['sha256'])
    if sha256(ROOT/PREFLIGHT/'manifest.json') != preflight['manifest_sha256']:
        raise ValueError('Spatial preflight manifest changed.')
    frozen = json.loads((ROOT/PREFLIGHT/'manifest.json').read_text())
    jobs = make_jobs()
    if jobs != frozen['jobs']:
        raise ValueError('Regenerated jobs differ from frozen preflight.')
    hashes = dict(preflight['sha256'])
    for name in ('holographic-bulk-midpoint32-acceptance-v1', 'holographic-bulk-local-blas-audit-v1'):
        report_name = 'data/derived/'+name+'/report.json'
        report = json.loads((ROOT/report_name).read_text())
        validate_hashes(ROOT, report['sha256'])
        if name.endswith('acceptance-v1'):
            if not all(report[k] is True for k in ('component_prerequisites', 'envelope_identities', 'aggregate_fields_exact')) or not all(report['numerical_gates'].values()):
                raise ValueError('Angular acceptance failed.')
        elif report.get('passed') is not True:
            raise ValueError('Local backend audit failed.')
        hashes[report_name] = sha256(ROOT/report_name)
        hashes.update(report['sha256'])
    hashes.update(local_dependencies())
    for name in (PREFLIGHT+'/report.json', PREFLIGHT+'/manifest.json',
                 'tests/test_holographic_bulk_exterior_spatial_run.py',
                 'docs/holographic_bulk_exterior_spatial_run_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    blas = LocalBlas(library)
    blas.product(np.ones((1, 1)), np.ones((1, 1)))
    binaries = loaded_binary_hashes()
    if str(Path(library).resolve()) not in binaries:
        raise ValueError('Requested library not present in loaded binary inventory.')
    ordered = schedule(jobs)
    spots = [j['key'] for j in ordered[:12]]
    return dict(jobs=jobs, sha256=hashes, library=str(Path(library).resolve()), binary_sha256=binaries,
                reference_spots=spots, workers=32, environment=environment(), scope='Full fixed-D3 crossed spatial control, not full metric/entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library', required=True)
    parser.add_argument('--resume', action='store_true')
    parser.add_argument('--max-new-jobs', type=int, default=32)
    args = parser.parse_args()
    if args.max_new_jobs < 0:
        raise ValueError('Use nonnegative batch size; zero means verify only.')
    require_single_threads()
    out = ROOT/'data/derived/holographic-bulk-exterior-spatial-run-v1'
    out.mkdir(parents=True, exist_ok=True)
    with (out/'run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        path = out/'manifest.json'
        if path.exists():
            if not args.resume:
                raise ValueError('Existing manifest requires explicit --resume.')
            manifest = json.loads(path.read_text())
            if str(Path(args.library).resolve()) != manifest['library']:
                raise ValueError('Cannot change backend on resume.')
        else:
            if args.resume:
                raise ValueError('No existing manifest to resume.')
            manifest = setup(args.library)
            atomic_json(path, manifest)
        validate_hashes(ROOT, manifest['sha256'])
        validate_hashes(Path('/'), manifest['binary_sha256'])
        if make_jobs() != manifest['jobs']:
            raise ValueError('Resumed geometry changed.')
        token, rows, files = digest(manifest), [], {}
        for receipt in sorted(out.glob('progress-*.json')):
            old_progress = json.loads(receipt.read_text())
            if old_progress['input_digest'] != token or old_progress['manifest_sha256'] != sha256(path):
                raise ValueError('Prior progress manifest identity changed.')
            if old_progress['checkpoint_sha256']:
                validate_hashes(out, old_progress['checkpoint_sha256'])
        spots = set(manifest['reference_spots'])
        expected = {j['key']: j for j in manifest['jobs']}
        for p in sorted(out.glob('checkpoint-*.json')):
            key = p.name[len('checkpoint-'):-5]
            if key not in expected:
                raise ValueError('Unexpected checkpoint.')
            rows.append(read_checkpoint(p, expected[key], token, manifest['binary_sha256'], key in spots))
            files[p.name] = sha256(p)
        completed = {r['job']['key'] for r in rows}
        pending = [j for j in schedule(manifest['jobs']) if j['key'] not in completed][:args.max_new_jobs]
        if pending:
            with ProcessPoolExecutor(max_workers=32, initializer=initialize_worker,
                                     initargs=(manifest['library'], manifest['binary_sha256'])) as pool:
                futures = [pool.submit(calculate, j, token, j['key'] in spots) for j in pending]
                for future in as_completed(futures):
                    row = future.result()
                    job = row['job']
                    verify_row(row, expected[job['key']], token, manifest['binary_sha256'], job['key'] in spots)
                    name = 'checkpoint-'+job['key']+'.json'
                    files[name] = atomic_json(out/name, dict(payload=row, payload_sha256=digest(row)))
                    rows.append(row)
                    print(f'Checkpoint {len(rows)}/{len(expected)}: {name}', flush=True)
        validate_hashes(ROOT, manifest['sha256'])
        validate_hashes(Path('/'), manifest['binary_sha256'])
        validate_hashes(out, files) if files else None
        progress = dict(completed=len(rows), total=len(expected), new_jobs=len(pending), input_digest=token,
                        manifest_sha256=sha256(path), checkpoint_sha256=files,
                        scope='Verified checkpoint inventory, not physical convergence.')
        progress_path = out/f'progress-{len(rows):04d}.json'
        if not progress_path.exists():
            atomic_json(progress_path, progress)
        if len(rows) == len(expected):
            _, old = prerequisites()
            _, m, previous = read_verified(TARGET)
            midpoint, _ = assemble(previous, m['jobs'])
            baseline = {key: combine([old[key], midpoint[key]], [.5, .5], 64) for key in old}
            report = aggregate(rows, manifest['jobs'], baseline)
            report.update(sha256=manifest['sha256'], checkpoint_sha256=dict(files, **{'manifest.json': sha256(path)}),
                          input_digest=token, scope=manifest['scope'])
            if (out/'report.json').exists():
                if json.loads((out/'report.json').read_text()) != json.loads(json.dumps(report)):
                    raise ValueError('Existing aggregate report fails exact replay.')
            else:
                atomic_json(out/'report.json', report)
            if not all(report['gates'].values()):
                raise SystemExit('Spatial convergence failed; evidence retained.')
        print(json.dumps({k: v for k, v in progress.items() if k != 'checkpoint_sha256'}), flush=True)


if __name__ == '__main__':
    main()
