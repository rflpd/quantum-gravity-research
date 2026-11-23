"""Matched-geometry response controls; not an exterior convergence claim."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
import json
from pathlib import Path

import numpy as np

from holographic_bulk_cached_collar_integral import (
    ROOT, digest, sha256, write_json, validate_hashes, require_single_threads)
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing
from holographic_bulk_euclidean_kernel_fast import contract

PILOT = 'data/derived/holographic-bulk-exterior-response-probe-v1/report.json'
CONTROL = 'data/derived/holographic-bulk-exterior-fourier-ring-control-v1/report.json'
CASES = ('baseline', 'source', 'azimuth', 'domain')


def preflight():
    hashes, reports = {}, {}
    for name in (PILOT, CONTROL):
        path = ROOT/name
        checksum = sha256(path)
        report = json.loads(path.read_text())
        validate_hashes(ROOT, report['sha256'])
        validate_hashes(path.parent, report['checkpoint_sha256'])
        if sha256(path) != checksum:
            raise ValueError('Prerequisite changed while reading.')
        for key, value in report['sha256'].items():
            if key in hashes and hashes[key] != value:
                raise ValueError('Conflicting prerequisite hashes.')
            hashes[key] = value
        hashes[name] = checksum
        reports[name] = report
    for key in ('fourier24', 'transition96', 'radial48', 'image64', 'benchmark_match', 'geometry24_to32'):
        if reports[CONTROL]['gates'].get(key) is not True:
            raise ValueError('Required fine evaluator control failed: '+key)
    manifest_path = (ROOT/PILOT).parent/'manifest.json'
    hashes[str(manifest_path.relative_to(ROOT))] = sha256(manifest_path)
    for name in ('scripts/holographic_bulk_exterior_fourier_response_control.py',
                 'tests/test_holographic_bulk_exterior_fourier_response_control.py',
                 'docs/holographic_bulk_exterior_fourier_response_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    return hashes, reports[PILOT], json.loads(manifest_path.read_text())


def make_jobs(manifest):
    jobs = []
    for case in CASES:
        for point_index in (0, 1):
            selected = sorted((j for j in manifest['jobs'] if j['case'] == case and j['point_index'] == point_index),
                              key=lambda j: j['start'])
            if not selected:
                raise ValueError('Missing legacy case.')
            nodes = np.concatenate([j['nodes'] for j in selected])
            volumes = np.concatenate([j['volumes'] for j in selected])
            for index, z in enumerate(np.unique(nodes[:, 0])):
                indices = np.flatnonzero(nodes[:, 0] == z)
                jobs.append(dict(key=f'{case}-{point_index}-{index:02d}', case=case, point_index=point_index,
                                 point=selected[0]['point'], source=selected[0]['config']['source'],
                                 z=float(z), indices=indices.tolist(), total_nodes=len(nodes),
                                 nodes=nodes[indices].tolist(), volumes=volumes[indices].tolist()))
    return jobs


@lru_cache(maxsize=4)
def calculator(source, order):
    return ExteriorFourierRing(source=source, order=order, cutoff=128., radial_order=36, transition=64)


def calculate(job, token):
    require_single_threads()
    nodes, volumes = np.asarray(job['nodes']), np.asarray(job['volumes'])
    result = {}
    for order in (24, 32):
        calc = calculator(job['source'], order)
        tensor, square = calc.stress_points(job['z'], nodes[:, 1:])
        terms = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(job['point'], nodes, tensor)
        if not np.all(np.isfinite(terms)):
            raise ValueError('Nonfinite response.')
        result[str(order)] = dict(tensor=tensor.tolist(), square=square.tolist(), terms=terms.tolist(),
                                  radial_normalization=calc.weight.normalization,
                                  source_mass=float(np.sum(calc.weights)))
    return dict(job=job, results=result, input_digest=token)


def relative(a, b):
    absolute = float(np.linalg.norm(np.asarray(a)-b))
    norm = float(np.linalg.norm(b))
    return dict(absolute=absolute, relative=absolute/norm if norm else None)


def aggregate(rows, jobs, pilot):
    expected = {j['key']: j for j in jobs}
    found = {r['job']['key']: r for r in rows}
    if len(found) != len(rows) or set(found) != set(expected) or any(r['job'] != expected[k] for k, r in found.items()):
        raise ValueError('Missing, duplicate or changed ring job.')
    ring_changes = [{key: relative(r['results']['24'][key], r['results']['32'][key])
                     for key in ('tensor', 'square')} for r in rows]
    totals, differences = {}, {}
    for case in CASES:
        totals[case], differences[case] = [], []
        for point_index in (0, 1):
            selected = [r for r in rows if r['job']['case'] == case and r['job']['point_index'] == point_index]
            count = selected[0]['job']['total_nodes']
            coverage = np.zeros(count, dtype=int)
            all_terms = {str(order): np.zeros((count, 3, 3)) for order in (24, 32)}
            reference = pilot['totals'][case][point_index]
            normalizations = set()
            for row in selected:
                indices = row['job']['indices']
                if len(set(indices)) != len(indices) or any(i < 0 or i >= count for i in indices):
                    raise ValueError('Invalid ring indices.')
                coverage[indices] += 1
                for order in all_terms:
                    value = row['results'][order]
                    if value['source_mass'] != reference['source_mass']:
                        raise ValueError('Source mass changed from legacy case.')
                    normalizations.add(value['radial_normalization'])
                    all_terms[order][indices] = value['terms']
            if np.any(coverage != 1) or len(normalizations) != 1:
                raise ValueError('Nonunit coverage or changed normalization.')
            values = {order: array.sum(axis=0).tolist() for order, array in all_terms.items()}
            totals[case].append(dict(point=reference['point'], values=values, nodes=count))
            differences[case].append(dict(momentum=relative(values['24'], values['32']),
                                           legacy=relative(reference['hTT_over_G'], values['32'])))
    def passed(values):
        return all(v['relative'] is not None and v['relative'] < 1e-3 for v in values)
    gates = {name: passed([v[name] for values in differences.values() for v in values]) for name in ('momentum', 'legacy')}
    gates.update({key: passed([v[key] for v in ring_changes]) for key in ('tensor', 'square')})
    return dict(totals=totals, differences=differences, ring_changes=ring_changes, gates=gates, threshold=1e-3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'data/derived/holographic-bulk-exterior-fourier-response-control-v1')
    parser.add_argument('--workers', type=int, default=32)
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('Require 1..32 workers.')
    require_single_threads()
    hashes, pilot, legacy_manifest = preflight()
    jobs = make_jobs(legacy_manifest)
    manifest = dict(sha256=hashes, jobs=jobs, workers=args.workers,
                    retained_prerequisite_failures=json.loads((ROOT/CONTROL).read_text())['gates'])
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
        raise ValueError('Manifest token changed.')
    report = aggregate(sorted(rows, key=lambda r: r['job']['key']), jobs, pilot)
    report.update(sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  scope='Matched legacy node geometry, not a new angular/source convergence result. '
                        'Finite Gaussian and Fourier approximations share a continuous target, not exact finite quadrature. '
                        'Legacy pilot remains unconverged. No full exterior/metric/entropy or novelty claim.')
    write_json(out/'report.json', report)
    print(json.dumps(report['gates']), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Response control failed; evidence retained.')


if __name__ == '__main__':
    main()
