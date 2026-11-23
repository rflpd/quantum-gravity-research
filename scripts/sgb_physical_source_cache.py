"""Frozen physical Ricci sources with checkpointing and precision checks."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np

import sgb_source_precision_audit as source
from sgb_nonpolynomial_qr import digest

ROOT = source.ROOT
OUT = ROOT/'data/derived/sgb-physical-source-cache-v1'
PROTOCOL = ROOT/'docs/sgb_physical_pilot_protocol.json'
GRID = ROOT/'data/derived/sgb-native-paired-design-v1/design.npz'


def initialize():
    global FN, MATRIX, ELLS
    FN = source.metric_function()
    data = json.loads(source.SCALAR.read_text())
    selected = [row for row in data['results'] if row['a'] == .85]
    assert len(selected) == 1
    coefficients = {int(k): np.array(v) for k, v in selected[0]['coefficients128'].items()}
    ELLS = sorted(coefficients)
    MATRIX = np.array([coefficients[ell] for ell in ELLS]).T
    assert MATRIX.shape == (129, 33) and ELLS == list(range(0, 65, 2))


def evaluate(task):
    index, point = task
    p0 = float(1+np.sqrt(1-.85**2))
    r0, u0 = float(p0/point[0]), float(point[1])
    pairs, rounded = {}, []
    for digits in (100, 120):
        with mp.workdps(digits):
            a, p, r, u = map(mp.mpf, (float(.85), p0, r0, u0))
            scalar = source.spectral_jets(MATRIX, ELLS, p/r, u, p)
            tensor, vacuum, residual = source.source_at(FN, a, r, u, scalar)
            selected = [tensor[b, c] for b, c in source.COMPONENTS]
            pairs[str(digits)] = dict(matrix=[[mp.nstr(tensor[i, j], 60) for j in range(4)] for i in range(4)],
                                      selected=[mp.nstr(v, 60) for v in selected],
                                      vacuum_max=mp.nstr(vacuum, 40),
                                      scalar_equation_absolute=mp.nstr(residual, 40),
                                      passed=bool(vacuum < mp.mpf('1e-60') and residual < mp.mpf('1e-7')))
            rounded.append([float(v) for v in selected])
    agrees = pairs['100']['matrix'] == pairs['120']['matrix']
    conversion = rounded[0] == rounded[1] == [float(v) for v in pairs['120']['selected']]
    return dict(index=index, point=list(point), r_binary64=r0, u_binary64=u0,
                pairs=pairs, rounded_selected=rounded[1], conversion_agrees=conversion,
                passed=agrees and conversion and all(row['passed'] for row in pairs.values()))


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--resume', action='store_true')
    mode.add_argument('--verify', action='store_true')
    parser.add_argument('--pilot', action='store_true')
    args = parser.parse_args()
    assert __debug__
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['source_precision_digits'] == [100, 120] and protocol['source_saved_digits'] == 60
    paths = {Path(__file__), PROTOCOL, GRID, Path(source.__file__), source.SCALAR,
             ROOT/'scripts/sgb_kerr_source.py', ROOT/'scripts/sgb_spectral_precision_audit.py',
             ROOT/'data/derived/sgb-source-identity-v1/report.json'}
    identity = json.loads((ROOT/'data/derived/sgb-source-identity-v1/report.json').read_text())
    assert identity['passed']
    for name, value in identity['hashes'].items():
        assert digest(ROOT/name) == value
        paths.add(ROOT/name)
    built = json.loads((GRID.parent/'report.json').read_text())
    assert digest(GRID) == built['array_sha256']
    paths.add(GRID.parent/'report.json')
    hashes = {str(path.relative_to(ROOT)): digest(path) for path in sorted(paths)}
    with np.load(GRID) as saved:
        points = saved['points']
    assert points.shape == (2313, 2)
    manifest = dict(hashes=hashes, source='physical Ricci source, not synthetic', workers=32)
    if args.resume or args.verify:
        assert json.loads((OUT/'manifest.json').read_text()) == manifest
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with (OUT/'manifest.json').open('x') as stream:
            stream.write(json.dumps(manifest, indent=2)+'\n')
    indices = protocol['pilot_indices'] if args.pilot else list(range(len(points)))
    rows, work = {}, []
    for index in indices:
        path = OUT/f'point-{index}.json'
        if args.resume and path.exists():
            row = json.loads(path.read_text())
            checksum = json.loads((OUT/f'point-{index}.sha256.json').read_text())
            assert digest(path) == checksum['sha256']
            assert row['index'] == index and row['point'] == list(points[index])
            rows[index] = row
        else:
            work.append((index, points[index]))
    print(f'Calculating {len(work)} physical sources, retaining {len(rows)} checkpoints', flush=True)
    with ProcessPoolExecutor(max_workers=min(32, max(1, len(work))), initializer=initialize) as pool:
        for count, row in enumerate(pool.map(evaluate, work), 1):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row, indent=2)+'\n')
                with (OUT/f'point-{row["index"]}.sha256.json').open('x') as stream:
                    stream.write(json.dumps(dict(sha256=digest(path)))+'\n')
            rows[row['index']] = row
            if count % 128 == 0 or count == len(work):
                print(f'{count}/{len(work)} physical sources complete', flush=True)
    ordered = [rows[index] for index in indices]
    arrays = dict(points=points, targets=np.array([row['pairs']['120']['selected'] for row in ordered]),
                  binary64_targets=np.array([row['rounded_selected'] for row in ordered]))
    passed = all(row['passed'] for row in ordered)
    archive = OUT/'sources.npz'
    if not args.pilot and passed:
        if args.verify:
            with np.load(archive) as saved:
                assert set(saved.files) == set(arrays)
                assert all(np.array_equal(saved[key], value) for key, value in arrays.items())
        else:
            with archive.open('xb') as stream:
                np.savez_compressed(stream, **arrays)
    assert hashes == {name: digest(ROOT/name) for name in hashes}
    report = dict(passed=passed, points=len(ordered), pilot=args.pilot, manifest=manifest,
                  failed_indices=[row['index'] for row in ordered if not row['passed']],
                  max_vacuum=float(max(float(pair['vacuum_max']) for row in ordered for pair in row['pairs'].values())),
                  max_scalar_equation_residual=float(max(float(pair['scalar_equation_absolute']) for row in ordered for pair in row['pairs'].values())),
                  conversions_agree=all(row['conversion_agrees'] for row in ordered),
                  array_sha256=digest(archive) if not args.pilot and passed else None,
                  point_hashes={f'point-{index}.json': digest(OUT/f'point-{index}.json') for index in indices},
                  scope='Fixed saved scalar interpolant and inherited physical Ricci source.100/120digit matrix agreement60digits and source binary64 conversion agreement; not exact rounding certification, scalar truncation bound, metric fit or new physics.')
    path = OUT/('pilot-report.json' if args.pilot else 'report.json')
    if args.verify:
        assert json.loads(path.read_text()) == report
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key: value for key, value in report.items() if key not in ('manifest', 'point_hashes')}, indent=2), flush=True)
    assert passed


if __name__ == '__main__':
    main()
