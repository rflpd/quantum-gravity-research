"""Full-grid checkpointed algebraic source cache retaining exact coefficient pairs."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np
import sgb_nonzero_boundary_source_pilot as pilot

ROOT = pilot.ROOT
OUT = ROOT/'data/derived/sgb-nonzero-boundary-source-cache-v1'


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--resume', action='store_true')
    args = parser.parse_args()
    assert __debug__
    previous_path = pilot.OUT/'report.json'
    previous = json.loads(previous_path.read_text())
    assert previous['passed']
    paths = {Path(__file__), Path(pilot.__file__), previous_path}
    for name, value in previous['hashes'].items():
        assert pilot.digest(ROOT/name) == value
        paths.add(ROOT/name)
    hashes = {str(path.relative_to(ROOT)): pilot.digest(path) for path in sorted(paths)}
    with np.load(pilot.GRID) as saved:
        points = saved['points']
    assert points.shape == (2313, 2)
    manifest = dict(hashes=hashes, workers=32, points=2313,
                    format='Exact rational pairs A,B representing A+B*sqrt(d); shared rational radicand d;60-digit decimal source values')
    if args.verify or args.resume:
        assert json.loads((OUT/'manifest.json').read_text()) == manifest
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with (OUT/'manifest.json').open('x') as stream:
            stream.write(json.dumps(manifest, indent=2)+'\n')
    if args.resume and (OUT/'report.json').exists():
        raise RuntimeError('Completed report exists; use --verify')
    rows, work = {}, []
    for index, point in enumerate(points):
        path = OUT/f'point-{index}.json'
        if args.resume and path.exists():
            receipt = json.loads((OUT/f'point-{index}.sha256.json').read_text())
            assert pilot.digest(path) == receipt['sha256']
            row = json.loads(path.read_text())
            assert row['index'] == index and row['point'] == list(point)
            rows[index] = row
        else:
            work.append((index, point))
    print(f'Computing {len(work)} sources; retaining {len(rows)} checkpoints', flush=True)
    with ProcessPoolExecutor(max_workers=32, initializer=pilot.initialize) as pool:
        for count, row in enumerate(pool.map(pilot.evaluate, work), 1):
            index = row['index']
            path = OUT/f'point-{index}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row, index
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row, indent=2)+'\n')
                with (OUT/f'point-{index}.sha256.json').open('x') as stream:
                    stream.write(json.dumps(dict(sha256=pilot.digest(path)))+'\n')
            rows[index] = row
            if count % 128 == 0 or count == len(work):
                print(f'{count}/{len(work)} sources complete', flush=True)
    ordered = [rows[index] for index in range(len(points))]
    pilot_match = all(rows[row['index']] == row for row in previous['rows'])
    radicands = {row['radicand'] for row in ordered}
    assert len(radicands) == 1
    failed = [row['index'] for row in ordered if not row['passed'] or not row['nonzero_source']]
    passed = not failed and pilot_match
    arrays = dict(points=points, radicand=np.array(ordered[0]['radicand']),
                  exact_source_pairs=np.array([row['exact_source_pairs'] for row in ordered]),
                  targets=np.array([row['pairs']['120']['exact'] for row in ordered]))
    archive = OUT/'sources.npz'
    if passed:
        if args.verify:
            with np.load(archive) as saved:
                assert set(saved.files) == set(arrays)
                assert all(np.array_equal(saved[key], value) for key, value in arrays.items())
        else:
            with archive.open('xb') as stream:
                np.savez_compressed(stream, **arrays)
    assert hashes == {name: pilot.digest(ROOT/name) for name in hashes}
    report = dict(passed=passed, points=len(ordered), pilot_exact=pilot_match, failed_indices=failed,
                  reconstruction_entries=sum(row['reconstruction_entries'] for row in ordered),
                  max_normalized_jet_error=max(float(pair['normalized_jet_error']) for row in ordered for pair in row['pairs'].values()),
                  max_normalized_source_error=max(float(pair['normalized_source_error']) for row in ordered for pair in row['pairs'].values()),
                  manifest=manifest, array_sha256=pilot.digest(archive) if passed else None,
                  point_hashes={f'point-{index}.json': pilot.digest(OUT/f'point-{index}.json') for index in range(len(points))},
                  scope='Full algebraic direct-metric source cache, true horizon retained.100/120digits60digit source agreement and1e-70normalized gates. No fit or physical-source qualification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == report
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key: value for key, value in report.items() if key not in ('manifest', 'point_hashes')}, indent=2), flush=True)
    assert passed


if __name__ == '__main__':
    main()
