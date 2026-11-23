"""Resolution diagnostics on a sealed partial inventory, never a convergence gate."""
import argparse
import json
from pathlib import Path

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes
from holographic_bulk_exterior_spatial_run import atomic_json

OUT = ROOT/'data/derived/holographic-bulk-exterior-spatial-run-v1'


def difference(low, high):
    low, high = np.asarray(low, dtype=float), np.asarray(high, dtype=float)
    if low.shape != high.shape or low.size == 0 or not np.all(np.isfinite(low)) or not np.all(np.isfinite(high)):
        raise ValueError('Require matching finite nonempty arrays.')
    change, scale = float(np.linalg.norm(low-high)), float(np.linalg.norm(high))
    return dict(absolute=change, reference_norm=scale, relative=change/scale if scale else None)


def compare_results(low, high):
    result = {name: difference(low[name], high[name]) for name in ('tensor', 'square', 'terms')}
    a, b = np.asarray(low['terms']), np.asarray(high['terms'])
    if a.ndim != 3 or a.shape[1:] != (3, 3):
        raise ValueError('Require nodewise3x3 contracted terms.')
    result['chunk_sum'] = difference(a.sum(axis=0), b.sum(axis=0))
    absolute_node = float(np.linalg.norm(a-b, axis=(1, 2)).sum())
    scale = result['chunk_sum']['reference_norm']
    result['absolute_node_change_sum'] = absolute_node
    result['absolute_node_change_over_chunk_sum'] = absolute_node/scale if scale else None
    result['reference_node_norm_sum'] = float(np.linalg.norm(b, axis=(1, 2)).sum())
    return result


def pair_identity(job):
    return job['case'], job['point_index'], tuple(job['indices'])


def require_same_geometry(a, b):
    for key in ('case', 'point_index', 'indices', 'nodes', 'volumes', 'point', 'z', 'total_nodes'):
        if a[key] != b[key]:
            raise ValueError('Source comparison geometry mismatch: '+key)


def summarize(rows):
    fourier, source, pairs = [], [], {}
    for row in rows:
        job = row['job']
        fourier.append(dict(key=job['key'], comparison=compare_results(row['results']['24'], row['results']['32'])))
        key = pair_identity(job)
        if job['source'] in pairs.setdefault(key, {}):
            raise ValueError('Duplicate source/geometry.')
        pairs[key][job['source']] = row
    for pair in pairs.values():
        if set(pair) != {48, 64}:
            continue
        low, high = pair[48], pair[64]
        require_same_geometry(low['job'], high['job'])
        source.append(dict(low_key=low['job']['key'], high_key=high['job']['key'],
                           comparison=compare_results(low['results']['32'], high['results']['32'])))
    maxima = {}
    for name, values in (('fourier', fourier), ('source', source)):
        maxima[name] = {}
        for field in ('tensor', 'square', 'terms', 'chunk_sum'):
            candidates = [v for v in values if v['comparison'][field]['relative'] is not None]
            winner = max(candidates, key=lambda v: v['comparison'][field]['relative']) if candidates else None
            maxima[name][field] = winner
    return dict(checkpoints=len(rows), paired_source_chunks=len(source),
                unpaired_geometries=sum(set(p) != {48, 64} for p in pairs.values()),
                fourier=fourier, source=source, maxima=maxima)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--progress', required=True)
    parser.add_argument('--guard-after', required=True)
    args = parser.parse_args()
    progress_path, after_path = OUT/args.progress, OUT/args.guard_after
    progress = json.loads(progress_path.read_text())
    after = json.loads(after_path.read_text())
    manifest_path = OUT/'manifest.json'
    manifest = json.loads(manifest_path.read_text())
    token = digest(manifest)
    if progress['manifest_sha256'] != sha256(manifest_path) or progress['input_digest'] != token:
        raise ValueError('Progress envelope mismatch.')
    audit = after['checkpoint_audit']
    if audit['checkpoint_sha256'] != progress['checkpoint_sha256'] or audit['completed'] != progress['completed'] or audit['contractions_exact'] is not True:
        raise ValueError('No matching completed contraction audit.')
    before_path = after_path.with_name(after_path.name.replace('-after.json', '-before.json'))
    if sha256(before_path) != after['before_sha256']:
        raise ValueError('Guard receipt pair mismatch.')
    before = json.loads(before_path.read_text())
    if before['manifest_sha256'] != sha256(manifest_path):
        raise ValueError('Guard manifest mismatch.')
    validate_hashes(ROOT, manifest['sha256'])
    validate_hashes(ROOT, before['sha256'])
    validate_hashes(OUT, progress['checkpoint_sha256'])
    jobs = {job['key']: job for job in manifest['jobs']}
    rows = []
    for name in sorted(progress['checkpoint_sha256']):
        envelope = json.loads((OUT/name).read_text())
        row = envelope['payload']
        if digest(row) != envelope['payload_sha256'] or row['input_digest'] != token or row['job'] != jobs[row['job']['key']]:
            raise ValueError('Checkpoint payload mismatch.')
        rows.append(row)
    if len(rows) != progress['completed'] or progress['total'] != len(jobs):
        raise ValueError('Inventory count mismatch.')
    report = summarize(rows)
    report['scope'] = 'Partial-grid resolution diagnostics, not full-domain integrals, certified errors, spatial convergence or a success gate. All comparisons retained; source pairs require identical geometry.'
    paths = [progress_path, after_path, before_path, manifest_path, Path(__file__),
             ROOT/'tests/test_holographic_bulk_spatial_partial_diagnostic.py']
    report['sha256'] = {str(path.relative_to(ROOT)): sha256(path) for path in paths}
    destination = ROOT/f"data/derived/holographic-bulk-spatial-partial-{len(rows):04d}-v1"
    destination.mkdir(exist_ok=False)
    atomic_json(destination/'report.json', report)
    print(json.dumps({k: report[k] for k in ('checkpoints', 'paired_source_chunks', 'unpaired_geometries', 'maxima')}), flush=True)


if __name__ == '__main__':
    main()
