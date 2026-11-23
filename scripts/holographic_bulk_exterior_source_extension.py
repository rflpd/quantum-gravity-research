"""Higher source orders with pointwise and cancellation-aware diagnostics."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import contextlib
import copy
import importlib.metadata
import io
import json
import os
import platform
import sys

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes, write_json, require_single_threads
from holographic_bulk_exterior_fourier_response_control import calculate, relative
from holographic_bulk_exterior_fourier_response_replay import read_verified, REFERENCE
from holographic_bulk_exterior_source_sequence import aggregate as previous_aggregate
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid

PREVIOUS = 'data/derived/holographic-bulk-exterior-source-sequence-v1/report.json'


def environment():
    capture = io.StringIO()
    with contextlib.redirect_stdout(capture):
        np.show_config()
    return dict(python=sys.version, executable=sys.executable, platform=platform.platform(),
                packages={n: importlib.metadata.version(n) for n in ('numpy', 'scipy', 'mpmath', 'sympy')},
                thread_variables={k: os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS',
                    'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')},
                numpy_config=capture.getvalue(), scope='Parent startup metadata; actual loaded library thread counts not inspected.')


def make_jobs(old_jobs, sources=(32, 48)):
    result = []
    for source in sources:
        for old in old_jobs:
            if old['source'] != 24:
                continue
            job = copy.deepcopy(old)
            job.update(source=source, case=f'source{source}', key=f's{source}-'+old['key'])
            result.append(job)
    if not result:
        raise ValueError('No source24 geometry.')
    return result


def assemble(rows, jobs):
    expected = {j['key']: j for j in jobs}
    found = {r['job']['key']: r for r in rows}
    if len(expected) != len(jobs) or len(found) != len(rows) or set(found) != set(expected):
        raise ValueError('Missing or duplicate job.')
    if any(row['job'] != expected[key] for key, row in found.items()):
        raise ValueError('Changed job.')
    values, totals = {}, {}
    for source in sorted({j['source'] for j in jobs}):
        mass = float(2*np.sum(source_grid(source, 2*source)[2]))
        totals[str(source)] = []
        for observer in (0, 1):
            selected = [r for r in rows if r['job']['source'] == source and r['job']['point_index'] == observer]
            if not selected:
                raise ValueError('Missing observer.')
            first = selected[0]['job']
            count = first['total_nodes']
            coverage = np.zeros(count, dtype=int)
            arrays = {str(o): {k: np.zeros((count, 3, 3) if k != 'square' else count)
                               for k in ('terms', 'tensor', 'square')} for o in (24, 32)}
            nodes, volumes = np.zeros((count, 3)), np.zeros(count)
            for row in selected:
                job = row['job']
                indices = job['indices']
                if job['point'] != first['point'] or job['total_nodes'] != count:
                    raise ValueError('Inconsistent geometry declaration.')
                if len(set(indices)) != len(indices) or any(i < 0 or i >= count for i in indices):
                    raise ValueError('Invalid indices.')
                coverage[indices] += 1
                nodes[indices], volumes[indices] = job['nodes'], job['volumes']
                for order in arrays:
                    v = row['results'][order]
                    if v['radial_normalization'] != CollarWeight(.04, .4, 36).normalization or not np.isclose(v['source_mass'], mass, rtol=1e-14, atol=0):
                        raise ValueError('Wrong source mass or Q36.')
                    for name, dest in arrays[order].items():
                        a = np.asarray(v[name])
                        if a.shape != dest[indices].shape or not np.all(np.isfinite(a)):
                            raise ValueError('Nonfinite or malformed field.')
                        dest[indices] = a
            if np.any(coverage != 1) or not np.all(np.isfinite(nodes)) or not np.all(np.isfinite(volumes)) or np.any(volumes <= 0):
                raise ValueError('Invalid coverage or geometry.')
            values[source, observer] = dict(arrays=arrays, nodes=nodes, volumes=volumes, point=first['point'])
            totals[str(source)].append(dict(point=first['point'], source_mass=mass, nodes=count,
                                            values={o: a['terms'].sum(axis=0).tolist() for o, a in arrays.items()}))
    return values, totals


def compare(a, b):
    if any(not np.array_equal(a[k], b[k]) for k in ('nodes', 'volumes', 'point')):
        raise ValueError('Comparison geometry changed.')
    x, y = a['arrays']['32'], b['arrays']['32']
    integrated = relative(x['terms'].sum(axis=0), y['terms'].sum(axis=0))
    total_norm = float(np.linalg.norm(y['terms'].sum(axis=0)))
    delta = np.linalg.norm(x['terms']-y['terms'], axis=(1, 2))
    pointwise = {}
    for key in ('tensor', 'square', 'terms'):
        pointwise[key] = [relative(xx, yy) for xx, yy in zip(x[key], y[key], strict=True)]
    return dict(integrated=integrated, pointwise=pointwise,
                absolute_node_change_sum=float(delta.sum()),
                absolute_node_change_over_total=float(delta.sum()/total_norm) if total_norm else None,
                fine_absolute_node_sum=float(np.linalg.norm(y['terms'], axis=(1, 2)).sum()),
                largest_changed_node=int(np.argmax(delta)))


def aggregate(rows, jobs, old_rows, old_jobs):
    current, totals = assemble(rows, jobs)
    previous, old_totals = assemble(old_rows, old_jobs)
    current.update(previous)
    totals.update(old_totals)
    source_changes = {f'{lo}_to_{hi}': [compare(current[lo, i], current[hi, i]) for i in (0, 1)]
                      for lo, hi in ((24, 32), (32, 48))}
    momentum = []
    for source in (32, 48):
        for observer in (0, 1):
            v = current[source, observer]
            a = dict(v, arrays={'32': v['arrays']['24']})
            momentum.append(dict(source=source, point_index=observer, change=compare(a, v)))
    def passes(numbers):
        return all(x is not None and np.isfinite(x) and x < 1e-3 for x in numbers)
    final = source_changes['32_to_48']
    gates = dict(source_integrated=passes([v['integrated']['relative'] for v in final]),
                 source_absolute_node_sum=passes([v['absolute_node_change_over_total'] for v in final]),
                 momentum_integrated=passes([v['change']['integrated']['relative'] for v in momentum]),
                 momentum_absolute_node_sum=passes([v['change']['absolute_node_change_over_total'] for v in momentum]))
    return dict(totals=totals, source_changes=source_changes, momentum=momentum, gates=gates, threshold=1e-3)


def main():
    require_single_threads()
    old, manifest, old_rows = read_verified(PREVIOUS)
    reference, _, _ = read_verified(REFERENCE)
    replay = previous_aggregate(sorted(old_rows, key=lambda r: r['job']['key']), manifest['jobs'], reference)
    if json.loads(json.dumps(replay)) != {k: old[k] for k in replay}:
        raise ValueError('Previous source report fails replay.')
    for key in ('momentum_integrated', 'momentum_tensor', 'momentum_square'):
        if old['gates'][key] is not True:
            raise ValueError('Previous Fourier check failed.')
    jobs = make_jobs(manifest['jobs'])
    hashes = dict(old['sha256'])
    for name in (PREVIOUS, 'scripts/holographic_bulk_exterior_source_extension.py',
                 'tests/test_holographic_bulk_exterior_source_extension.py',
                 'docs/holographic_bulk_exterior_source_extension_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    metadata = dict(jobs=jobs, sha256=hashes, workers=32, environment=environment(), retained_previous_gates=old['gates'])
    token = digest(metadata)
    out = ROOT/'data/derived/holographic-bulk-exterior-source-extension-v1'
    out.mkdir(parents=True, exist_ok=False)
    files = {'manifest.json': write_json(out/'manifest.json', metadata)}
    rows = []
    with ProcessPoolExecutor(max_workers=32) as pool:
        for future in as_completed([pool.submit(calculate, j, token) for j in jobs]):
            row = future.result()
            rows.append(row)
            name = row['job']['key']+'.json'
            files[name] = write_json(out/name, dict(payload=row, payload_sha256=digest(row)))
            print(f'Jobs {len(rows)}/{len(jobs)}', flush=True)
    validate_hashes(ROOT, hashes)
    validate_hashes(out, files)
    if any(r['input_digest'] != token for r in rows):
        raise ValueError('Changed input identity.')
    selected = [r for r in old_rows if r['job']['source'] == 24]
    report = aggregate(rows, jobs, selected, [r['job'] for r in selected])
    report.update(sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  scope='Fixed coarse distance3 geometry. Refinement differences, not certified errors. '
                        'No spatial/cutoff/domain convergence, full metric or entropy claim.')
    write_json(out/'report.json', report)
    print(json.dumps(report['gates']), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Source extension failed; evidence retained.')


if __name__ == '__main__':
    main()
