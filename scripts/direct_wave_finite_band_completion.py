"""Extend raw plunge coverage to [-2,2], retaining separate band error budgets."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.special import roots_legendre

from direct_wave_negative_split import digest
from direct_wave_offgrid_band import case
from direct_wave_offgrid_time_refinement import transform


def envelope(rows):
    return np.sum([r['weight'] * abs(
        np.array([complex(*v) for v in r['rows'][1]['totals']]) -
        np.array([complex(*v) for v in r['rows'][0]['totals']])) for r in rows], axis=0)


def main():
    parent = Path('data/derived/direct-wave-negative-split-refinement-v1')
    upper = Path('data/derived/direct-wave-outer-bands-v1')
    source, extra = parent/'responses.npz', upper/'responses.npz'
    for folder, path in ((parent, source), (upper, extra)):
        assert digest(path) == json.loads((folder/'summary.json').read_text())['arrays_sha256']
    with np.load(source) as data:
        time, base = data['time'], data['total']
    with np.load(extra) as data:
        assert np.array_equal(time, data['time'])
        upper_fine, upper_coarse = data['upper'], data['upper_coarse']
    saved = json.loads((upper/'report.json').read_text())
    oldrows = [r for r in saved['rows'] if r['band_name'] == 'upper']
    assert saved['batch_terminal'] and len(oldrows) == 96
    assert all(r['status'] == 'complete' for r in oldrows)
    for row in oldrows:
        assert digest(upper/'upper'/f"angular_{row['order']}_{row['index']}.json") == row['angular_sha256']
        for run in row['rows']:
            assert digest(Path(run['arrays'])) == run['arrays_sha256']
    out = Path('data/derived/direct-wave-finite-band-completion-v1')
    out.mkdir(exist_ok=False)
    paths = list(Path('scripts').glob('direct_wave_*.py'))
    paths += [source, extra, parent/'summary.json', upper/'summary.json', upper/'report.json',
              Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')]
    hashes = {str(path): digest(path) for path in paths}
    bands = dict(negative_outer=(-2., -1.65), negative_inner=(-1.65, -1.3),
                 positive_outer=(1.7, 2.))
    jobs = []
    for name, (left, right) in bands.items():
        folder = out/name
        folder.mkdir()
        for order in (32, 64):
            nodes, weights = roots_legendre(order)
            jobs.extend((name, folder, order, index,
                         float((left+right)/2+(right-left)*x/2),
                         float((right-left)*w/2))
                        for index, (x, w) in enumerate(zip(nodes, weights)))
    rows = []
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures = {pool.submit(case, folder, order, index, omega, weight): name
                   for name, folder, order, index, omega, weight in jobs}
        for future in as_completed(futures):
            row = {**future.result(), 'band_name': futures[future]}
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(
                rows=sorted(rows, key=lambda r: (r['band_name'], r['order'], r['index'])),
                batch_terminal=len(rows) == len(jobs), bands=bands, workers=16,
                hashes=hashes), indent=2)+'\n')
            if len(rows) % 16 == 0 or row['status'] != 'complete':
                print(json.dumps(dict(completed=len(rows), total=len(jobs),
                                      status=row['status'])), flush=True)
    complete = len(rows) == 288 and all(r['status'] == 'complete' for r in rows)
    if not complete:
        (out/'summary.json').write_text(json.dumps(dict(execution_complete=False,
            failed_jobs=[r for r in rows if r['status'] != 'complete'],
            scope='Incomplete new bands; no expanded total constructed'), indent=2)+'\n')
        return
    for row in rows:
        assert digest(out/row['band_name']/f"angular_{row['order']}_{row['index']}.json") == row['angular_sha256']
        for run in row['rows']:
            assert digest(Path(run['arrays'])) == run['arrays_sha256']
    estimates = dict(positive_inner=(upper_coarse, upper_fine,
        envelope([r for r in oldrows if r['order'] == 64])))
    for name in bands:
        group = [r for r in rows if r['band_name'] == name]
        coarse, fine = [transform([r for r in group if r['order'] == order], time)
                        for order in (32, 64)]
        estimates[name] = coarse, fine, envelope([r for r in group if r['order'] == 64])
    addition = sum(value[1] for value in estimates.values())
    intervals = []
    for left, right in ((100, 200), (240, 280), (280, 320), (320, 400), (0, 400)):
        mask = (time >= left) & (time <= right)
        def norm(value):
            return np.sqrt(simpson(abs(value[:, mask])**2, x=time[mask], axis=1))
        denominator = norm(base)
        details = {}
        aggregate = np.zeros(3)
        for name, (coarse, fine, env) in estimates.items():
            freq = norm(fine-coarse)/denominator
            src = np.sqrt(right-left)*env/denominator
            aggregate += freq+src
            details[name] = dict(addition_over_base=(norm(fine)/denominator).tolist(),
                quadrature_over_base=freq.tolist(), source_change_bound_over_base=src.tolist(),
                quadrature_over_addition=(norm(fine-coarse)/norm(fine)).tolist())
        intervals.append(dict(interval=[left, right], bands=details,
            combined_addition_over_base=(norm(addition)/denominator).tolist(),
            sum_of_band_resolution_changes_over_base=aggregate.tolist(),
            impact_gate_pass=bool(np.all(aggregate < .001))))
    arrays = dict(time=time, base=base, addition=addition, total=base+addition)
    for name, (coarse, fine, _) in estimates.items():
        arrays[name] = fine
        arrays[name+'_coarse'] = coarse
    path = out/'responses.npz'
    np.savez(path, **arrays)
    summary = dict(execution_complete=True, intervals=intervals, durations=[30, 60, 90],
        verified_new_arrays=576, verified_new_angular_files=288,
        reused_arrays=192, reused_angular_files=96,
        new_strict_source_failures=sum(max(r['sampling_relative']) > 1e-8 for r in rows),
        reused_strict_source_failures=sum(max(r['sampling_relative']) > 1e-8 for r in oldrows),
        max_new_source_sampling=max(max(r['sampling_relative']) for r in rows),
        impact_threshold=.001, arrays_sha256=digest(path),
        scope='Raw finite band [-2,2] with qualified zero estimate. Band error budgets '
              'cover resolution changes only, not true errors or omitted tails. '
              'Observer angular factor, reference Gaussian and strain conversion absent.')
    (out/'summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()
