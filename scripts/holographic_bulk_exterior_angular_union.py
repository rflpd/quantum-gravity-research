"""Reuse interleaved angular nodes as a weighted 32-angle periodic rule."""
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_exterior_fourier_response_control import relative
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_source_extension import assemble, compare
from holographic_bulk_exterior_angular_cross import preflight, aggregate, CASES
from holographic_bulk_exterior_angular_geometry_audit import validate_cases

REFERENCE = 'data/derived/holographic-bulk-exterior-angular-cross-v1/report.json'


def combine(values, fractions, count):
    if len(values) != len(fractions) or sum(fractions) != 1. or any(x <= 0 for x in fractions):
        raise ValueError('Require positive normalized rule fractions.')
    point = values[0]['point']
    if any(not np.array_equal(v['point'], point) for v in values):
        raise ValueError('Different observers.')
    result = dict(point=point, nodes=np.concatenate([v['nodes'] for v in values]),
                  volumes=np.concatenate([f*v['volumes'] for f, v in zip(fractions, values)]), arrays={})
    for order in ('24', '32'):
        result['arrays'][order] = {key: np.concatenate([(f if key == 'terms' else 1.)*v['arrays'][order][key]
                                                       for f, v in zip(fractions, values)])
                                    for key in ('tensor', 'square', 'terms')}
    nodes, volumes = result['nodes'], result['volumes']
    center = np.asarray(point)[1:]
    for z in np.unique(nodes[:, 0]):
        mask = nodes[:, 0] == z
        xy, w = nodes[mask, 1:]-center, volumes[mask]
        if len(xy) != count or np.any(w <= 0) or not np.all(w == w[0]):
            raise ValueError('Wrong angular count or weights.')
        radius = np.linalg.norm(xy[0])
        indices = np.rint(np.mod(np.arctan2(xy[:, 1], xy[:, 0]), 2*np.pi)*count/(2*np.pi)).astype(int)%count
        if set(indices) != set(range(count)):
            raise ValueError('Angular phase gap or duplicate.')
        phi = 2*np.pi*indices/count
        expected = radius*np.column_stack((np.cos(phi), np.sin(phi)))
        if not np.allclose(xy, expected, rtol=5e-14, atol=5e-14):
            raise ValueError('Not the declared interleaved periodic rule.')
    if not np.all(np.isfinite(nodes)) or not np.all(np.isfinite(volumes)):
        raise ValueError('Nonfinite union.')
    return result


def evaluate(baseline, rotated, midpoint):
    union16, union32 = {}, {}
    totals = {}
    for key in baseline:
        union16[key] = combine([baseline[key], rotated[key]], [.5, .5], 16)
        union32[key] = combine([baseline[key], rotated[key], midpoint[key]], [.25, .25, .5], 32)
        source, observer = key
        totals[f'{source}-{observer}'] = {name: value[key]['arrays']['32']['terms'].sum(axis=0).tolist()
                                         for name, value in (('aligned16', union16), ('midpoint16', midpoint), ('aligned32', union32))}
    source = [compare(union32[48, i], union32[64, i]) for i in (0, 1)]
    momentum, spatial, phase = [], [], []
    for ns in (48, 64):
        for i in (0, 1):
            current = union32[ns, i]
            low = dict(current, arrays={'32': current['arrays']['24']})
            momentum.append(dict(source=ns, point_index=i, change=compare(low, current)))
            h = current['arrays']['32']['terms'].sum(axis=0)
            h_mid = midpoint[ns, i]['arrays']['32']['terms'].sum(axis=0)
            h_aligned = union16[ns, i]['arrays']['32']['terms'].sum(axis=0)
            spatial.append(dict(source=ns, point_index=i, change=relative(h_mid, h)))
            phase.append(dict(source=ns, point_index=i, change=relative(h_aligned, h_mid)))
    def passes(numbers):
        return all(v is not None and np.isfinite(v) and v < 1e-3 for v in numbers)
    gates = dict(source_integrated=passes([v['integrated']['relative'] for v in source]),
                 source_absolute_node_sum=passes([v['absolute_node_change_over_total'] for v in source]),
                 midpoint16_to_aligned32=passes([v['change']['relative'] for v in spatial]),
                 phase16=passes([v['change']['relative'] for v in phase]),
                 momentum_integrated=passes([v['change']['integrated']['relative'] for v in momentum]),
                 momentum_absolute_node_sum=passes([v['change']['absolute_node_change_over_total'] for v in momentum]))
    return dict(totals=totals, source_changes=source, momentum=momentum, spatial_changes=spatial,
                phase16_changes=phase, gates=gates, threshold=1e-3)


def main():
    report, manifest, rows = read_verified(REFERENCE)
    _, baseline, base_rows, base_jobs, _ = preflight()
    audit = validate_cases(manifest['jobs'], baseline)
    replay = aggregate(rows, manifest['jobs'], base_rows, base_jobs)
    if json.loads(json.dumps(replay)) != {k: report[k] for k in replay}:
        raise ValueError('Angular report fails replay.')
    values = {}
    for case in CASES:
        rr = [r for r in rows if r['job']['case'] == case]
        values[case], _ = assemble(rr, [r['job'] for r in rr])
    result = evaluate(baseline, values['rotated8'], values['midpoint16'])
    hashes = dict(report['sha256'])
    for name in (REFERENCE, 'scripts/holographic_bulk_exterior_angular_geometry_audit.py',
                 'tests/test_holographic_bulk_exterior_angular_geometry_audit.py',
                 'scripts/holographic_bulk_exterior_angular_union.py',
                 'tests/test_holographic_bulk_exterior_angular_union.py',
                 'docs/holographic_bulk_exterior_angular_union_review_20261015.md',
                 'docs/holographic_bulk_exterior_angular_union_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    result.update(sha256=hashes, geometry_audit=audit, original_angular_gates=report['gates'],
                  scope='Algebraic reuse of sampled nodes, not independent field evaluations. '
                        '32-angle aligned periodic rule at fixed radial4/polar4/distance3. '
                        'No general alias-free or full exterior/entropy certificate.')
    out = ROOT/'data/derived/holographic-bulk-exterior-angular-union-v1'
    out.mkdir(parents=True, exist_ok=False)
    write_json(out/'report.json', result)
    print(json.dumps(result['gates']), flush=True)
    if not all(result['gates'].values()):
        raise SystemExit('Angular union failed; evidence retained.')


if __name__ == '__main__':
    main()
