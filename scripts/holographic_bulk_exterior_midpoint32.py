"""Complement aligned32 by midpoint32 and reuse a checked aligned64 union."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, sha256, digest, validate_hashes, write_json, require_single_threads
from holographic_bulk_exterior_fourier_response_control import calculate, relative
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_source_extension import assemble, compare, environment
from holographic_bulk_exterior_angular_cross import preflight as cross_preflight, aggregate as cross_aggregate, CASES
from holographic_bulk_exterior_angular_union import REFERENCE as CROSS, combine, evaluate as union_evaluate
from holographic_bulk_exterior_angular_geometry_audit import validate_cases
from holographic_bulk_exterior_geometry_audit import validate_jobs
from holographic_bulk_exterior_geodesic import exterior_nodes

REFERENCE = 'data/derived/holographic-bulk-exterior-angular-union-v1/report.json'


def prerequisites():
    prior = json.loads((ROOT/REFERENCE).read_text())
    validate_hashes(ROOT, prior['sha256'])
    cross, manifest, rows = read_verified(CROSS)
    _, baseline, br, bj, _ = cross_preflight()
    validate_cases(manifest['jobs'], baseline)
    replay = cross_aggregate(rows, manifest['jobs'], br, bj)
    if json.loads(json.dumps(replay)) != {k: cross[k] for k in replay}:
        raise ValueError('Crossed angular report fails replay.')
    values = {}
    for case in CASES:
        rr = [r for r in rows if r['job']['case'] == case]
        values[case], _ = assemble(rr, [r['job'] for r in rr])
    replay = union_evaluate(baseline, values['rotated8'], values['midpoint16'])
    if json.loads(json.dumps(replay)) != {k: prior[k] for k in replay}:
        raise ValueError('Aligned32 report fails replay.')
    for gate in ('source_integrated', 'source_absolute_node_sum', 'momentum_integrated', 'momentum_absolute_node_sum'):
        if prior['gates'][gate] is not True:
            raise ValueError('Aligned32 prerequisite failed: '+gate)
    aligned = {key: combine([baseline[key], values['rotated8'][key], values['midpoint16'][key]], [.25, .25, .5], 32)
               for key in baseline}
    return prior, aligned


def make_jobs(aligned):
    jobs = []
    for source in (48, 64):
        for observer in (0, 1):
            point = aligned[source, observer]['point']
            nodes, volumes = exterior_nodes(point, distance=3., radial_order=4, angular_order=4, azimuth=32)
            for ring, z in enumerate(np.unique(nodes[:, 0])):
                all_indices = np.flatnonzero(nodes[:, 0] == z)
                for start in range(0, len(all_indices), 16):
                    indices = all_indices[start:start+16]
                    jobs.append(dict(key=f's{source}-{observer}-{ring:02d}-{start:02d}', case='midpoint32',
                                     source=source, point_index=observer, point=point, z=float(z),
                                     indices=indices.tolist(), total_nodes=len(nodes), nodes=nodes[indices].tolist(),
                                     volumes=volumes[indices].tolist()))
    validate_jobs(jobs, {48, 64})
    return jobs


def validate_midpoint(value, old):
    if not np.array_equal(value['point'], old['point']):
        raise ValueError('Observer changed from aligned32.')
    nodes, volumes = value['nodes'], value['volumes']
    if nodes.shape != old['nodes'].shape or not np.array_equal(np.unique(nodes[:, 0]), np.unique(old['nodes'][:, 0])):
        raise ValueError('Wrong radial/polar rule or angular count.')
    center = np.asarray(old['point'])[1:]
    error = 0.
    for z in np.unique(nodes[:, 0]):
        mask = nodes[:, 0] == z
        old_mask = old['nodes'][:, 0] == z
        xy = nodes[mask, 1:]-center
        old_xy = old['nodes'][old_mask, 1:]-center
        radius = np.linalg.norm(old_xy[0])
        phi = 2*np.pi*(np.arange(32)+.5)/32
        expected = radius*np.column_stack((np.cos(phi), np.sin(phi)))
        if xy.shape != (32, 2) or not np.allclose(xy, expected, rtol=5e-14, atol=5e-14):
            raise ValueError('Not the independent midpoint32 geometry.')
        if not np.all(old['volumes'][old_mask] == old['volumes'][old_mask][0]) or not np.all(volumes[mask] == old['volumes'][old_mask][0]):
            raise ValueError('Angular measure changed.')
        error = max(error, float(np.max(np.abs(xy-expected))))
    return error


def aggregate(rows, jobs, aligned):
    if {j['case'] for j in jobs} != {'midpoint32'}:
        raise ValueError('Unexpected case.')
    validate_jobs(jobs, {48, 64})
    midpoint, midpoint_totals = assemble(rows, jobs)
    errors = {f'{s}-{i}': validate_midpoint(v, aligned[s, i]) for (s, i), v in midpoint.items()}
    union = {key: combine([aligned[key], midpoint[key]], [.5, .5], 64) for key in aligned}
    totals = {'midpoint32': midpoint_totals, 'aligned64': {}}
    source_changes, momentum = {}, {}
    for name, values in (('midpoint32', midpoint), ('aligned64', union)):
        source_changes[name] = [compare(values[48, i], values[64, i]) for i in (0, 1)]
        momentum[name] = []
        for source in (48, 64):
            for observer in (0, 1):
                v = values[source, observer]
                low = dict(v, arrays={'32': v['arrays']['24']})
                momentum[name].append(dict(source=source, point_index=observer, change=compare(low, v)))
                if name == 'aligned64':
                    totals[name][f'{source}-{observer}'] = {o: a['terms'].sum(axis=0).tolist() for o, a in v['arrays'].items()}
    phase, refinement, mixed = [], [], []
    for observer in (0, 1):
        old_delta = aligned[64, observer]['arrays']['32']['terms'].sum(axis=0)-aligned[48, observer]['arrays']['32']['terms'].sum(axis=0)
        new_delta = midpoint[64, observer]['arrays']['32']['terms'].sum(axis=0)-midpoint[48, observer]['arrays']['32']['terms'].sum(axis=0)
        norm = float(np.linalg.norm(midpoint[64, observer]['arrays']['32']['terms'].sum(axis=0)))
        mixed.append(dict(point_index=observer, tensor=(new_delta-old_delta).tolist(),
                          absolute=float(np.linalg.norm(new_delta-old_delta)),
                          relative=float(np.linalg.norm(new_delta-old_delta)/norm) if norm else None))
        for source in (48, 64):
            key = source, observer
            a, b, c = [v[key]['arrays']['32']['terms'].sum(axis=0) for v in (aligned, midpoint, union)]
            phase.append(dict(source=source, point_index=observer, change=relative(a, b)))
            refinement.append(dict(source=source, point_index=observer, change=relative(b, c)))
    def passes(numbers):
        return all(v is not None and np.isfinite(v) and v < 1e-3 for v in numbers)
    gates = dict(phase32=passes([v['change']['relative'] for v in phase]),
                 midpoint32_to_aligned64=passes([v['change']['relative'] for v in refinement]),
                 mixed=passes([v['relative'] for v in mixed]))
    for name in source_changes:
        gates[name+'_source_integrated'] = passes([v['integrated']['relative'] for v in source_changes[name]])
        gates[name+'_source_absolute_node_sum'] = passes([v['absolute_node_change_over_total'] for v in source_changes[name]])
        gates[name+'_momentum_integrated'] = passes([v['change']['integrated']['relative'] for v in momentum[name]])
        gates[name+'_momentum_absolute_node_sum'] = passes([v['change']['absolute_node_change_over_total'] for v in momentum[name]])
    return dict(totals=totals, source_changes=source_changes, momentum=momentum, phase32=phase,
                refinement=refinement, mixed=mixed, geometry_errors=errors, gates=gates, threshold=1e-3)


def main():
    require_single_threads()
    prior, aligned = prerequisites()
    jobs = make_jobs(aligned)
    # Audit generated complete geometry before evaluating any field.
    for source in (48, 64):
        for observer in (0, 1):
            selected = [j for j in jobs if j['source'] == source and j['point_index'] == observer]
            count = selected[0]['total_nodes']
            value = dict(point=selected[0]['point'], nodes=np.zeros((count, 3)), volumes=np.zeros(count))
            for job in selected:
                value['nodes'][job['indices']] = job['nodes']
                value['volumes'][job['indices']] = job['volumes']
            validate_midpoint(value, aligned[source, observer])
    hashes = dict(prior['sha256'])
    for name in (REFERENCE, 'scripts/holographic_bulk_exterior_midpoint32.py',
                 'tests/test_holographic_bulk_exterior_midpoint32.py',
                 'docs/holographic_bulk_exterior_midpoint32_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    manifest = dict(jobs=jobs, sha256=hashes, workers=32, environment=environment(), retained_prior_gates=prior['gates'])
    token = digest(manifest)
    out = ROOT/'data/derived/holographic-bulk-exterior-midpoint32-v1'
    out.mkdir(parents=True, exist_ok=False)
    files = {'manifest.json': write_json(out/'manifest.json', manifest)}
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
        raise ValueError('Input identity changed.')
    report = aggregate(rows, jobs, aligned)
    report.update(sha256=hashes, checkpoint_sha256=files, input_digest=token,
                  scope='Midpoint32/derived aligned64 at fixed radial4/polar4/distance3. Correlated angular checks; '
                        'not general alias-free, spatial/domain/cutoff convergence or full metric/entropy.')
    write_json(out/'report.json', report)
    print(json.dumps(report['gates']), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Midpoint32 control failed; evidence retained.')


if __name__ == '__main__':
    main()
