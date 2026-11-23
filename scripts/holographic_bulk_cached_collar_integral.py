"""Bounded source64 collar integral with shared, immutable radial snapshots.

Fresh output directories only: checkpoints are evidence, not a resume API.
Set numerical-library thread counts externally before starting Python.
"""
import argparse
import ast
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path

import numpy as np

from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_collar_response_run import POINTS
from holographic_bulk_euclidean_kernel_fast import contract
from holographic_bulk_heat_preparation import GAP
from holographic_bulk_metric import source_grid
from holographic_bulk_moment_snapshot import CachedMomentPlane, write_snapshot
from holographic_bulk_radial_source_contraction import grid
from holographic_bulk_source_partition_build import build_partition
from holographic_bulk_trace_green import green_times_four_pi

ROOT = Path(__file__).resolve().parents[1]
CONFIG = dict(order=16, cutoff=384., radial_order=36, transition=64)
MOMENT_ORDER = 24
CASES = (('baseline', 5, 4), ('radial', 5, 6), ('spatial', 7, 6))
THREAD_VARS = ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
               'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')
PREREQUISITES = {
    'source64': ('data/derived/holographic-bulk-collar-source64-v1/report.json',
                 ('source_refinement', 'builder_control', 'mass')),
    'momentum': ('data/derived/holographic-bulk-collar-momentum-v1/report.json',
                 ('order16_to_order24', 'order24_to_cutoff512', 'partition_mass')),
    'panel': ('data/derived/holographic-bulk-collar-panel-probe-v1/report.json',
              ('order5_to7',)),
}


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, allow_nan=False).encode()).hexdigest()


def write_json(path, value):
    with Path(path).open('x') as stream:
        json.dump(value, stream, indent=2, sort_keys=True, allow_nan=False)
    return sha256(path)


def validate_hashes(root, hashes):
    if not isinstance(hashes, dict) or not hashes:
        raise ValueError('Missing recorded input hashes.')
    for name, expected in hashes.items():
        path = (root/name).resolve()
        if not path.is_relative_to(root.resolve()) or sha256(path) != expected:
            raise ValueError(f'Input hash mismatch: {name}')


def preflight(root=ROOT):
    """Require fine gates while retaining all historical failed gates verbatim."""
    evidence, hashes = {}, {}
    for label, (name, required) in PREREQUISITES.items():
        path = root/name
        before = sha256(path)
        report = json.loads(path.read_text())
        validate_hashes(root, report.get('sha256'))
        if sha256(path) != before:
            raise ValueError(f'Prerequisite changed while reading: {name}')
        for gate in required:
            if report.get('gates', {}).get(gate) is not True:
                raise ValueError(f'Prerequisite failed or missing: {label}.{gate}')
        for dependency, checksum in report['sha256'].items():
            if dependency in hashes and hashes[dependency] != checksum:
                raise ValueError(f'Conflicting prerequisite hashes: {dependency}')
            hashes[dependency] = checksum
        hashes[name] = before
        evidence[label] = dict(path=name, sha256=before, required=list(required),
                               gates=report['gates'])
    return evidence, hashes


def dependency_hashes():
    """Hash the local import closure, including dependencies omitted by old reports."""
    pending = [Path(__file__).resolve()]
    paths = set()
    while pending:
        path = pending.pop()
        if path in paths:
            continue
        paths.add(path)
        for node in ast.walk(ast.parse(path.read_text())):
            modules = ([node.module] if isinstance(node, ast.ImportFrom) else
                       [a.name for a in node.names] if isinstance(node, ast.Import) else [])
            for module in modules:
                if module:
                    candidate = ROOT/'scripts'/(module.split('.')[0]+'.py')
                    if candidate.is_file():
                        pending.append(candidate)
    paths.add(ROOT/'tests/test_holographic_bulk_cached_collar_integral.py')
    return {str(p.relative_to(ROOT)): sha256(p) for p in sorted(paths)}


def require_single_threads():
    if any(os.environ.get(name) != '1' for name in THREAD_VARS):
        raise ValueError('Set all numerical thread variables to 1 externally: '+', '.join(THREAD_VARS))


def make_jobs():
    jobs = []
    for case, spatial, radial in CASES:
        radii, weights = grid((0., .02, .08, .2, .4), [radial]*4)
        for index, (s, ds) in enumerate(zip(radii, weights)):
            for part in range(8):
                jobs.append(dict(case=case, index=index, s=float(s), ds=float(ds),
                                 spatial_order=spatial, partition_index=part))
    return jobs


def job_key(job):
    return f"{job['case']}-{job['index']:02d}-part{job['partition_index']}"


def spatial_grid(order):
    xe = np.linspace(-2., 2., 17)
    ye = sorted(set(xe.tolist()+[-GAP, -GAP/2, GAP/2, GAP]))
    x, wx = grid(xe, [order]*(len(xe)-1))
    y, wy = grid(ye, [order]*(len(ye)-1))
    return x, wx, y, wy


def snapshot_worker(path, s):
    calc = BlasContinuumPlane(source=2, **CONFIG)
    checksum = write_snapshot(path, calc, s, MOMENT_ORDER)
    return dict(path=str(path), s=s, sha256=checksum, moment_order=MOMENT_ORDER)


def integrate_plane(calc, job, coordinates, moment_order=MOMENT_ORDER):
    s, ds = job['s'], job['ds']
    x, wx, y, wy = coordinates
    tensor, _, extra = calc.plane(s, x, y, moment_order=moment_order)
    xx, yy = np.meshgrid(x, y, indexing='ij')
    measure = wx[:, None]*wy[None, :]
    sources = np.column_stack((np.full(xx.size, s), xx.ravel(), yy.ravel()))
    tensors = tensor.transpose(2, 3, 0, 1).reshape(-1, 3, 3)
    values = []
    for point in POINTS:
        terms = 16*np.pi*s*ds*contract(point, sources, tensors)*measure.ravel()[:, None, None]
        trace_terms = -green_times_four_pi(*point, s, xx, yy)*extra*measure*ds/s**3
        values.append(dict(point=point, hTT_over_G=np.sum(terms, axis=0).tolist(),
                           psi_extra_over_G=float(np.sum(trace_terms)),
                           partition_tensor_absolute_integral=float(np.linalg.norm(terms, axis=(1, 2)).sum()),
                           partition_trace_absolute_integral=float(np.abs(trace_terms).sum())))
    return values


def calculate(job, snapshot, input_digest):
    require_single_threads()
    if sha256(snapshot['path']) != snapshot['sha256'] or snapshot['s'] != job['s']:
        raise ValueError('Snapshot checksum or depth mismatch.')
    base, part = build_partition(64, job['partition_index'], 8, **CONFIG)
    calc = CachedMomentPlane(base, snapshot['path'], job['s'], MOMENT_ORDER)
    values = integrate_plane(calc, job, spatial_grid(job['spatial_order']))
    return dict(job=job, partition=part, values=values, snapshot_sha256=snapshot['sha256'],
                input_digest=input_digest)


def relative_change(a, b):
    numerator = float(np.linalg.norm(np.asarray(a)-b))
    denominator = float(np.linalg.norm(b))
    # Undefined relative changes fail without writing nonstandard JSON infinity.
    return numerator/denominator if denominator else None


def aggregate(rows, jobs, expected_mass):
    expected = {job_key(j): j for j in jobs}
    found = {job_key(r['job']): r for r in rows}
    if len(found) != len(rows) or set(found) != set(expected):
        raise ValueError('Missing, extra or duplicate job checkpoints.')
    for key, row in found.items():
        if row['job'] != expected[key] or row['partition']['index'] != row['job']['partition_index'] or row['partition']['count'] != 8:
            raise ValueError('Checkpoint job identity mismatch.')
    totals, mass_errors = {}, []
    for case, _, _ in CASES:
        selected = sorted((r for r in rows if r['job']['case'] == case), key=lambda r: job_key(r['job']))
        for index in sorted({r['job']['index'] for r in selected}):
            mass = sum(r['partition']['source_weight'] for r in selected if r['job']['index'] == index)
            mass_errors.append(abs(mass/expected_mass-1))
        values = []
        for i, point in enumerate(POINTS):
            values.append(dict(point=point,
                hTT_over_G=np.sum([r['values'][i]['hTT_over_G'] for r in selected], axis=0).tolist(),
                psi_extra_over_G=sum(r['values'][i]['psi_extra_over_G'] for r in selected),
                tensor_absolute_integral_upper_bound=sum(r['values'][i]['partition_tensor_absolute_integral'] for r in selected),
                trace_absolute_integral_upper_bound=sum(r['values'][i]['partition_trace_absolute_integral'] for r in selected)))
        totals[case] = values
    changes = {}
    for name, low, high in (('radial', 'baseline', 'radial'), ('spatial', 'radial', 'spatial')):
        changes[name] = {}
        for kind, field in (('tensor', 'hTT_over_G'), ('trace', 'psi_extra_over_G')):
            errors = [relative_change(a[field], b[field]) for a, b in zip(totals[low], totals[high])]
            changes[name][kind] = None if None in errors else max(errors)
    gates = {name: all(v is not None and np.isfinite(v) and v < 1e-3 for v in change.values())
             for name, change in changes.items()}
    gates['partition_mass'] = bool(max(mass_errors) < 1e-14)
    return dict(totals=totals, changes=changes, gates=gates, mass_error=max(mass_errors))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'data/derived/holographic-bulk-cached-collar-integral-v1')
    parser.add_argument('--workers', type=int, default=32)
    parser.add_argument('--preflight', action='store_true', help='Validate prerequisites only; create no output.')
    args = parser.parse_args(argv)
    if not 1 <= args.workers <= 32:
        parser.error('--workers must be between 1 and 32')
    evidence, inputs = preflight()
    if args.preflight:
        print(json.dumps(evidence, indent=2))
        return
    require_single_threads()
    for name, checksum in dependency_hashes().items():
        if name in inputs and inputs[name] != checksum:
            raise ValueError(f'Implementation changed after preflight: {name}')
        inputs[name] = checksum
    validate_hashes(ROOT, inputs)
    jobs = make_jobs()
    depths = sorted({job['s'] for job in jobs})
    assert len(jobs) == 512 and len(depths) == 40
    manifest = dict(sha256=inputs, prerequisites=evidence, jobs=jobs, config=CONFIG,
                    moment_order=MOMENT_ORDER, source=64, partitions=8, workers=args.workers,
                    thread_environment={name: os.environ[name] for name in THREAD_VARS})
    input_digest = digest(manifest)
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    files = {'manifest.json': write_json(out/'manifest.json', manifest)}
    snapshots, rows = {}, []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(snapshot_worker, out/f'moments-{i:02d}.npz', s) for i, s in enumerate(depths)]
        for future in as_completed(futures):
            snapshot = future.result()
            snapshots[snapshot['s']] = snapshot
            name = Path(snapshot['path']).name
            files[name] = snapshot['sha256']
            files[name+'.json'] = write_json(out/(name+'.json'), dict(snapshot=snapshot, input_digest=input_digest))
            print(f'Snapshots {len(snapshots)}/40', flush=True)
        futures = [pool.submit(calculate, job, snapshots[job['s']], input_digest) for job in jobs]
        for future in as_completed(futures):
            row = future.result()
            rows.append(row)
            name = job_key(row['job'])+'.json'
            files[name] = write_json(out/name, dict(payload=row, payload_sha256=digest(row)))
            print(f'Jobs {len(rows)}/512: {name}', flush=True)
    validate_hashes(ROOT, inputs)
    validate_hashes(out, files)
    for row in rows:
        if row['input_digest'] != input_digest or row['snapshot_sha256'] != snapshots[row['job']['s']]['sha256']:
            raise ValueError('Checkpoint provenance mismatch.')
    report = aggregate(rows, jobs, float(2*np.sum(source_grid(64, 128)[2])))
    report.update(sha256=inputs, checkpoint_sha256=files, input_digest=input_digest,
                  prerequisites=evidence, snapshots=list(snapshots.values()),
                  threshold=1e-3, mass_threshold=1e-14, workers=args.workers,
                  domain=dict(z=[0., .4], x=[-2., 2.], y=[-2., 2.]),
                  scope='Finite collar window only; missing spatial tails and exterior response. No full metric, entropy, or uniform source/momentum error claim. Historical failed prerequisite gates retained. Summed partition absolute integrals are upper bounds on total-source spatial absolute integrals, not measured total-source cancellation. No source renormalization.')
    write_json(out/'report.json', report)
    if not all(report['gates'].values()):
        raise SystemExit('Integrated refinement failed; report and checkpoints retained.')


if __name__ == '__main__':
    main()
