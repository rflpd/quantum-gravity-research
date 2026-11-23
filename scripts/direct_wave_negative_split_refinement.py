"""Refine negative-band panels without overwriting earlier failed checks."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.special import roots_legendre

from direct_wave_negative_split import digest
from direct_wave_offgrid_band import case
from direct_wave_offgrid_time_refinement import transform


def main():
    parent = Path('data/derived/direct-wave-negative-split-v1')
    source = parent / 'responses.npz'
    assert digest(source) == json.loads((parent / 'summary.json').read_text())['arrays_sha256']
    with np.load(source) as data:
        time, base = data['time'], data['base']
        split64, global128 = data['split64'], data['global128']
    out = Path('data/derived/direct-wave-negative-split-refinement-v1')
    out.mkdir(exist_ok=False)
    paths = list(Path('scripts').glob('direct_wave_*.py'))
    paths += [source, parent / 'summary.json',
              Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')]
    hashes = {str(path): digest(path) for path in paths}
    jobs = []
    panels = [(-1.3, -.8), (-.8, -.3)]
    nodes, weights = roots_legendre(96)
    for panel, (left, right) in enumerate(panels):
        folder = out / f'panel_{panel}'
        folder.mkdir()
        jobs.extend((panel, folder, 96, index,
                     float((left+right)/2 + (right-left)/2*x),
                     float((right-left)/2*w))
                    for index, (x, w) in enumerate(zip(nodes, weights)))
    rows = []
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures = {pool.submit(case, folder, order, index, omega, weight): panel
                   for panel, folder, order, index, omega, weight in jobs}
        for future in as_completed(futures):
            row = {**future.result(), 'panel': futures[future]}
            rows.append(row)
            (out / 'report.json').write_text(json.dumps(dict(
                rows=sorted(rows, key=lambda r: (r['panel'], r['index'])),
                batch_terminal=len(rows) == len(jobs), workers=16,
                panels=panels, hashes=hashes), indent=2) + '\n')
            if len(rows) % 16 == 0 or row['status'] != 'complete':
                print(json.dumps(dict(completed=len(rows), total=len(jobs),
                                      status=row['status'])), flush=True)
    assert len(rows) == 192 and all(r['status'] == 'complete' for r in rows)
    for row in rows:
        angular = out / f"panel_{row['panel']}" / f"angular_96_{row['index']}.json"
        assert digest(angular) == row['angular_sha256']
        for run in row['rows']:
            assert digest(Path(run['arrays'])) == run['arrays_sha256']
    fine = sum(transform([r for r in rows if r['panel'] == panel], time)
               for panel in range(2))
    envelope = np.sum([r['weight'] * abs(
        np.array([complex(*v) for v in r['rows'][1]['totals']]) -
        np.array([complex(*v) for v in r['rows'][0]['totals']]))
        for r in rows], axis=0)
    intervals = []
    for left, right in ((100, 200), (240, 280), (280, 320), (320, 400), (0, 400)):
        mask = (time >= left) & (time <= right)
        def norm(value):
            return np.sqrt(simpson(abs(value[:, mask])**2, x=time[mask], axis=1))
        denominator = norm(base)
        refinement = norm(fine-split64) / denominator
        cross = norm(fine-global128) / denominator
        source_change = np.sqrt(right-left) * envelope / denominator
        intervals.append(dict(interval=[left, right],
            addition_over_base=(norm(fine)/denominator).tolist(),
            split64_to96_over_base=refinement.tolist(),
            split64_to96_over_addition=(norm(fine-split64)/norm(fine)).tolist(),
            global128_difference_over_base=cross.tolist(),
            source_change_bound_over_base=source_change.tolist(),
            impact_gate_pass=bool(np.all(np.maximum(refinement, cross)+source_change < .001))))
    arrays = out / 'responses.npz'
    np.savez(arrays, time=time, base=base, split96=fine, split64=split64,
             global128=global128, total=base+fine)
    summary = dict(intervals=intervals, durations=[30, 60, 90],
        strict_sampling_failures=sum(max(r['sampling_relative']) > 1e-8 for r in rows),
        max_source_sampling=max(max(r['sampling_relative']) for r in rows),
        execution_complete=True, total_impact_threshold=.001,
        verified_arrays=384, verified_angular_files=192,
        arrays_sha256=digest(arrays),
        scope='Finite-band resolution change only; strict source failures retained; '
              'no true-error or omitted-tail bound, no independent physical validation.')
    (out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()
