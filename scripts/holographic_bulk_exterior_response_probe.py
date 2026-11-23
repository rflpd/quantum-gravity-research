"""Parallel finite-ball exterior pilot; failed refinements remain evidence."""
import argparse
import ast
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
import json
from pathlib import Path

import numpy as np

from holographic_bulk_cached_collar_integral import (
    ROOT, digest, sha256, write_json, validate_hashes, require_single_threads,
    THREAD_VARS)
from holographic_bulk_continuum_exterior import ContinuumExterior
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_euclidean_kernel_fast import contract
from holographic_bulk_exterior_geodesic import exterior_nodes

POINTS = ((.8, .3, .4), (1., 0., 0.))
REFERENCE = 'data/derived/holographic-bulk-cached-collar-integral-v1/report.json'


def configurations():
    base = dict(source=8, xorder=8, yorder=8, radial_order=36)
    grid = dict(distance=3., radial_order=4, angular_order=4, azimuth=8)
    return {
        'baseline': (base, grid),
        'radial': (base, dict(grid, radial_order=6)),
        'polar': (base, dict(grid, angular_order=6)),
        'azimuth': (base, dict(grid, azimuth=12)),
        'source': (dict(base, source=12), grid),
        'heat_x': (dict(base, xorder=12), grid),
        'heat_y': (dict(base, yorder=12), grid),
        'source_radial': (dict(base, radial_order=48), grid),
        'domain': (base, dict(grid, distance=6.)),
    }


def make_jobs(chunk=16):
    if not isinstance(chunk, int) or chunk < 1:
        raise ValueError('Positive integer chunk size required.')
    jobs = []
    for name, (config, quadrature) in configurations().items():
        for point_index, point in enumerate(POINTS):
            nodes, volumes = exterior_nodes(point, radius=.4, **quadrature)
            for start in range(0, len(nodes), chunk):
                stop = min(start+chunk, len(nodes))
                jobs.append(dict(key=f'{name}-{point_index}-{start:05d}', case=name,
                                 point_index=point_index, point=list(point), config=config,
                                 quadrature=quadrature, start=start, stop=stop, total_nodes=len(nodes),
                                 nodes=nodes[start:stop].tolist(), volumes=volumes[start:stop].tolist()))
    return jobs


@lru_cache(maxsize=6)
def calculator(config):
    calc = ContinuumExterior(**dict(config))
    # Refine the radial integral of the SAME continuous raw/Q36 density.
    calc.weight.normalization = CollarWeight(.04, .4, 36).normalization
    return calc


def calculate(job, input_digest):
    require_single_threads()
    calc = calculator(tuple(sorted(job['config'].items())))
    nodes, volumes = np.asarray(job['nodes']), np.asarray(job['volumes'])
    tensors = np.array([calc.stress(*p)[0] for p in nodes])
    terms = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(job['point'], nodes, tensors)
    if not np.all(np.isfinite(terms)):
        raise ValueError('Nonfinite exterior response.')
    return dict(job=job, input_digest=input_digest,
                hTT_over_G=terms.sum(axis=0).tolist(),
                sampled_tensor_absolute_integral=float(np.linalg.norm(terms, axis=(1, 2)).sum()),
                radial_normalization=calc.weight.normalization,
                source_mass=float(np.sum(calc.weights)))


def aggregate(rows, jobs):
    expected = {j['key']: j for j in jobs}
    found = {r['job']['key']: r for r in rows}
    if len(found) != len(rows) or set(found) != set(expected):
        raise ValueError('Missing, duplicate or unexpected checkpoint.')
    if any(r['job'] != expected[key] for key, r in found.items()):
        raise ValueError('Checkpoint job mismatch.')
    if len({r['radial_normalization'] for r in rows}) != 1:
        raise ValueError('Radial normalization changed across cases.')
    totals = {}
    for case in configurations():
        totals[case] = []
        for index, point in enumerate(POINTS):
            selected = sorted((r for r in rows if r['job']['case'] == case and r['job']['point_index'] == index),
                              key=lambda r: r['job']['start'])
            cursor = 0
            for r in selected:
                j = r['job']
                if j['start'] != cursor or j['stop']-j['start'] != len(j['nodes']):
                    raise ValueError('Noncontiguous node coverage.')
                cursor = j['stop']
            if not selected or cursor != selected[-1]['job']['total_nodes']:
                raise ValueError('Incomplete node coverage.')
            masses = [r['source_mass'] for r in selected]
            if min(masses) != max(masses):
                raise ValueError('Inconsistent source mass within case.')
            tensor = np.sum([r['hTT_over_G'] for r in selected], axis=0)
            norm = float(np.linalg.norm(tensor))
            totals[case].append(dict(point=list(point), hTT_over_G=tensor.tolist(),
                                     source_mass=masses[0], nodes=cursor,
                                     sampled_tensor_absolute_integral=sum(r['sampled_tensor_absolute_integral'] for r in selected),
                                     relative_trace=float(abs(np.trace(tensor))/norm) if norm else None))
    changes = {}
    for case in configurations():
        if case == 'baseline':
            continue
        relative, absolute = [], []
        for a, b in zip(totals['baseline'], totals[case]):
            difference = float(np.linalg.norm(np.array(a['hTT_over_G'])-b['hTT_over_G']))
            norm = float(np.linalg.norm(b['hTT_over_G']))
            absolute.append(difference)
            relative.append(difference/norm if norm else None)
        changes[case] = dict(max_absolute=max(absolute), max_relative=None if None in relative else max(relative))
    gates = {name: bool(v['max_relative'] is not None and v['max_relative'] < 1e-3) for name, v in changes.items()}
    gates['tracefree'] = all(r['relative_trace'] is not None and r['relative_trace'] < 1e-10
                             for values in totals.values() for r in values)
    return dict(totals=totals, changes=changes, gates=gates, threshold=1e-3)


def input_hashes():
    path = ROOT/REFERENCE
    before = sha256(path)
    reference = json.loads(path.read_text())
    validate_hashes(ROOT, reference['sha256'])
    validate_hashes(path.parent, reference['checkpoint_sha256'])
    if sha256(path) != before or any(reference['gates'].get(k) is not True for k in ('radial', 'spatial', 'partition_mass')):
        raise ValueError('Completed collar prerequisite changed or failed.')
    inputs = dict(reference['sha256'])
    inputs[REFERENCE] = before
    pending, seen = [Path(__file__).resolve()], set()
    while pending:
        item = pending.pop()
        if item in seen:
            continue
        seen.add(item)
        for node in ast.walk(ast.parse(item.read_text())):
            modules = [node.module] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names] if isinstance(node, ast.Import) else []
            for module in modules:
                candidate = ROOT/'scripts'/((module or '').split('.')[0]+'.py')
                if candidate.is_file():
                    pending.append(candidate)
    seen.add(ROOT/'tests/test_holographic_bulk_exterior_response_probe.py')
    seen.add(ROOT/'docs/holographic_bulk_exterior_response_probe_protocol_20261015.md')
    for item in seen:
        name, checksum = str(item.relative_to(ROOT)), sha256(item)
        if name in inputs and inputs[name] != checksum:
            raise ValueError('Conflicting frozen implementation: '+name)
        inputs[name] = checksum
    validate_hashes(ROOT, inputs)
    return inputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'data/derived/holographic-bulk-exterior-response-probe-v1')
    parser.add_argument('--workers', type=int, default=32)
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('workers must be between 1 and 32')
    require_single_threads()
    hashes = input_hashes()
    jobs = make_jobs()
    manifest = dict(sha256=hashes, jobs=jobs, workers=args.workers,
                    numerical_threads=1, scope='Finite-ball exterior pilot only; no completed metric/entropy.')
    token = digest(manifest)
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    files = {'manifest.json': write_json(out/'manifest.json', manifest)}
    rows = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for future in as_completed([pool.submit(calculate, job, token) for job in jobs]):
            row = future.result()
            rows.append(row)
            name = row['job']['key']+'.json'
            files[name] = write_json(out/name, dict(payload=row, payload_sha256=digest(row)))
            print(f'Jobs {len(rows)}/{len(jobs)}: {name}', flush=True)
    validate_hashes(ROOT, hashes)
    validate_hashes(out, files)
    if any(r['input_digest'] != token for r in rows):
        raise ValueError('Checkpoint provenance mismatch.')
    report = aggregate(rows, jobs)
    report.update(sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  scope='Scalar exterior only, z>R within distance3 or6. No collar or local conformal response. '
                        'Domain comparison is empirical, not an omitted-tail certificate. '
                        'Source/Gaussian/collar quadratures approximate the continuous source; '
                        'no entropy, full metric, novelty or unification claim. Original weights retained.')
    write_json(out/'report.json', report)
    print(json.dumps(report['changes']), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Exterior pilot refinement failed; evidence retained.')


if __name__ == '__main__':
    main()
