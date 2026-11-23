"""Cross source48/64 with rotated and independently refined azimuth grids."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes, write_json, require_single_threads
from holographic_bulk_exterior_fourier_response_control import calculate, relative
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_source_extension import assemble, compare, environment
from holographic_bulk_exterior_source_continue import aggregate as source_replay, REFERENCE as SOURCE48
from holographic_bulk_exterior_geometry_audit import validate_jobs
from holographic_bulk_exterior_geodesic import exterior_nodes

SOURCE64 = 'data/derived/holographic-bulk-exterior-source64-v1/report.json'
CASES = ('rotated8', 'midpoint16')


def make_jobs(baseline):
    jobs = []
    for case in CASES:
        for source in (48, 64):
            for observer in (0, 1):
                old = baseline[source, observer]
                point = old['point']
                if case == 'rotated8':
                    nodes = old['nodes'].copy()
                    xy = nodes[:, 1:]-np.asarray(point)[1:]
                    phase = np.pi/8
                    rotation = np.array([[np.cos(phase), -np.sin(phase)], [np.sin(phase), np.cos(phase)]])
                    nodes[:, 1:] = xy@rotation.T+np.asarray(point)[1:]
                    volumes = old['volumes'].copy()
                else:
                    nodes, volumes = exterior_nodes(point, distance=3., radial_order=4, angular_order=4, azimuth=16)
                for index, z in enumerate(np.unique(nodes[:, 0])):
                    indices = np.flatnonzero(nodes[:, 0] == z)
                    jobs.append(dict(key=f'{case}-s{source}-{observer}-{index:02d}', case=case, source=source,
                                     point_index=observer, point=point, z=float(z), indices=indices.tolist(),
                                     total_nodes=len(nodes), nodes=nodes[indices].tolist(), volumes=volumes[indices].tolist()))
    for case in CASES:
        validate_jobs([j for j in jobs if j['case'] == case], {48, 64})
    return jobs


def aggregate(rows, jobs, baseline_rows, baseline_jobs):
    expected = {j['key']: j for j in jobs}
    found = {r['job']['key']: r for r in rows}
    if len(expected) != len(jobs) or len(found) != len(rows) or set(found) != set(expected):
        raise ValueError('Missing or duplicate angular job.')
    if any(r['job'] != expected[k] for k, r in found.items()) or {j['case'] for j in jobs} != set(CASES):
        raise ValueError('Changed angular job or case.')
    validate_jobs(baseline_jobs, {48, 64})
    baseline, base_totals = assemble(baseline_rows, baseline_jobs)
    totals = {'baseline8': base_totals}
    source, spatial, mixed, momentum = {}, {}, {}, {}
    for case in CASES:
        selected = [r for r in rows if r['job']['case'] == case]
        case_jobs = [j for j in jobs if j['case'] == case]
        validate_jobs(case_jobs, {48, 64})
        values, totals[case] = assemble(selected, case_jobs)
        source[case] = [compare(values[48, i], values[64, i]) for i in (0, 1)]
        spatial[case], mixed[case], momentum[case] = [], [], []
        for observer in (0, 1):
            delta_base = baseline[64, observer]['arrays']['32']['terms'].sum(axis=0)-baseline[48, observer]['arrays']['32']['terms'].sum(axis=0)
            delta_new = values[64, observer]['arrays']['32']['terms'].sum(axis=0)-values[48, observer]['arrays']['32']['terms'].sum(axis=0)
            h64 = values[64, observer]['arrays']['32']['terms'].sum(axis=0)
            norm = float(np.linalg.norm(h64))
            change = delta_new-delta_base
            mixed[case].append(dict(point_index=observer, tensor=change.tolist(), absolute=float(np.linalg.norm(change)),
                                    relative_to_fine64=float(np.linalg.norm(change)/norm) if norm else None))
            for ns in (48, 64):
                current = values[ns, observer]
                h = current['arrays']['32']['terms'].sum(axis=0)
                old_h = baseline[ns, observer]['arrays']['32']['terms'].sum(axis=0)
                spatial[case].append(dict(source=ns, point_index=observer, change=relative(old_h, h)))
                low = dict(current, arrays={'32': current['arrays']['24']})
                momentum[case].append(dict(source=ns, point_index=observer, change=compare(low, current)))
    def passes(numbers):
        return all(x is not None and np.isfinite(x) and x < 1e-3 for x in numbers)
    gates = {}
    for case in CASES:
        gates[case] = dict(source_integrated=passes([v['integrated']['relative'] for v in source[case]]),
                           source_absolute_node_sum=passes([v['absolute_node_change_over_total'] for v in source[case]]),
                           spatial=passes([v['change']['relative'] for v in spatial[case]]),
                           mixed=passes([v['relative_to_fine64'] for v in mixed[case]]),
                           momentum_integrated=passes([v['change']['integrated']['relative'] for v in momentum[case]]),
                           momentum_absolute_node_sum=passes([v['change']['absolute_node_change_over_total'] for v in momentum[case]]))
    return dict(totals=totals, source_changes=source, spatial_changes=spatial, mixed_changes=mixed,
                momentum=momentum, gates=gates, threshold=1e-3)


def preflight():
    r64, m64, rows64 = read_verified(SOURCE64)
    r48, m48, rows48 = read_verified(SOURCE48)
    rows48 = [r for r in rows48 if r['job']['source'] == 48]
    jobs48 = [r['job'] for r in rows48]
    rebuilt = source_replay(rows64, m64['jobs'], rows48, jobs48)
    if json.loads(json.dumps(rebuilt)) != {k: r64[k] for k in rebuilt} or not all(r64['gates'].values()):
        raise ValueError('Source64 replay or prerequisite failed.')
    baseline_rows = rows48+rows64
    baseline_jobs = jobs48+m64['jobs']
    validate_jobs(baseline_jobs, {48, 64})
    baseline, _ = assemble(baseline_rows, baseline_jobs)
    hashes = dict(r64['sha256'])
    for name in (SOURCE64, 'scripts/holographic_bulk_exterior_geometry_audit.py',
                 'tests/test_holographic_bulk_exterior_geometry_audit.py',
                 'scripts/holographic_bulk_exterior_angular_cross.py',
                 'tests/test_holographic_bulk_exterior_angular_cross.py',
                 'docs/holographic_bulk_exterior_angular_cross_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    return hashes, baseline, baseline_rows, baseline_jobs, r48['gates']


def main():
    require_single_threads()
    hashes, baseline, baseline_rows, baseline_jobs, old_failures = preflight()
    jobs = make_jobs(baseline)
    metadata = dict(jobs=jobs, sha256=hashes, workers=32, environment=environment(),
                    retained_source32_to48_gates=old_failures)
    token = digest(metadata)
    out = ROOT/'data/derived/holographic-bulk-exterior-angular-cross-v1'
    out.mkdir(parents=True, exist_ok=False)
    files = {'manifest.json': write_json(out/'manifest.json', metadata)}
    rows = []
    with ProcessPoolExecutor(max_workers=32) as pool:
        for future in as_completed([pool.submit(calculate, j, token) for j in jobs]):
            row = future.result()
            rows.append(row)
            name = row['job']['key']+'.json'
            files[name] = write_json(out/name, dict(payload=row, payload_sha256=digest(row)))
            print(f'Jobs {len(rows)}/{len(jobs)}: {name}', flush=True)
    validate_hashes(ROOT, hashes)
    validate_hashes(out, files)
    if any(r['input_digest'] != token for r in rows):
        raise ValueError('Manifest token mismatch.')
    result = aggregate(rows, jobs, baseline_rows, baseline_jobs)
    result.update(sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  scope='Source/azimuth crossed checks at fixed distance3, radial4/polar4. '
                        'No full spatial/domain/cutoff convergence or complete metric/entropy claim.')
    write_json(out/'report.json', result)
    print(json.dumps(result['gates']), flush=True)
    if not all(v for case in result['gates'].values() for v in case.values()):
        raise SystemExit('Angular cross failed; evidence retained.')


if __name__ == '__main__':
    main()
