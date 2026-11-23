"""Checkpointed paired native designs with fixed HP inputs and source."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import json
import multiprocessing
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_combined_native_operators as combined
import sgb_native_resolution_maps as maps
from sgb_factored_infinity import size
from sgb_angular_contracted_field import AngularField
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = combined.ROOT
BASE_OUT = ROOT/'data/derived/sgb-native-resolution-design-v1'
OUT = BASE_OUT
PROTOCOL = maps.PROTOCOL
PILOT = ROOT/'data/derived/sgb-native-resolution-pilot-v1/report.json'


def column(index):
    with mp.workdps(100):
        parameters = TRANSFORM[:, index].tolist()
        boundary = BoundaryProfiles(parameters, N, LMAX, P, A, HORIZON)
        fields, profiles = {}, {}
        raw, corrected = np.empty((len(POINTS), 8), dtype=np.longdouble), np.empty((len(POINTS), 8), dtype=np.longdouble)
        for i, (r, u) in enumerate(COORDINATES):
            if u not in fields:
                fields[u] = AngularField(parameters, N, LMAX, P, u)
                profiles[u] = boundary.profiles(u)
            values = fields[u].jets(P/r)
            addition = correction(profiles[u], HORIZON, r)
            for k, row in enumerate(OPERATORS[i]):
                value = mp.fsum(v*w for v, w in zip(row, values))
                change = mp.fsum(row[j]*addition[j] for j in range(12))
                raw[i, k] = np.longdouble(mp.nstr(value, 50))
                corrected[i, k] = np.longdouble(mp.nstr(value+change, 50))
        return index, raw, corrected


def main():
    global TRANSFORM, POINTS, COORDINATES, OPERATORS, P, A, HORIZON, N, LMAX, FREE, OUT
    parser = argparse.ArgumentParser()
    parser.add_argument('--level', choices=('low','high'), required=True)
    parser.add_argument('--resume', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--pilot', action='store_true')
    args = parser.parse_args()
    assert not (args.resume and args.verify)
    OUT = BASE_OUT/args.level
    protocol = json.loads(PROTOCOL.read_text())
    N, LMAX = protocol['levels'][args.level]['n'], protocol['levels'][args.level]['lmax']
    assert protocol['spin_binary64']==.85 and protocol['assembly_digits']==100
    level_dir = maps.OUT/args.level
    level_metadata = json.loads((level_dir/'report.json').read_text())
    level_replay = json.loads((level_dir/'replay.json').read_text())
    pilot = json.loads(PILOT.read_text())
    assert level_metadata['passed'] and level_replay['passed'] and pilot['passed']
    assert level_replay['observed']==level_metadata
    assert level_metadata['n']==N and level_metadata['lmax']==LMAX
    for checked in (level_metadata,pilot):
        for name,value in checked['hashes'].items():
            assert combined.digest(ROOT/name)==value
    map_path = level_dir/'transform.npz'
    assert combined.digest(map_path)==level_metadata['array_sha256']
    FREE = level_metadata['shape'][1]
    report = json.loads((combined.OUT/'report.json').read_text())
    assert report['passed']
    for name, value in report['hashes'].items():
        assert combined.digest(ROOT/name) == value
    source_path = combined.OUT/'operators.npz'
    assert combined.digest(source_path) == report['array_sha256']
    data = np.load(source_path)
    POINTS = data['points']
    TRANSFORM = np.load(map_path)['rounded']
    assert TRANSFORM.shape == (size(N,LMAX), FREE) and POINTS.shape == (2313, 2)
    paths = [Path(__file__), PROTOCOL, source_path, combined.OUT/'report.json', map_path,
             level_dir/'report.json',level_dir/'replay.json',PILOT,
             ROOT/'docs/sgb_native_paired_design_protocol.md']
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_angular_contracted_field',
        'sgb_contracted_boundary', 'sgb_native_horizon', 'sgb_stable_boundary_profiles',
        'sgb_factored_infinity', 'sgb_spectral_precision_audit', 'sgb_rotating_decay_weights')]
    manifest = dict(level=args.level,n=N,lmax=LMAX,hashes={str(p.relative_to(ROOT)):combined.digest(p) for p in paths},
                    precision=100, conversion='mp action ->50digit decimal ->longdouble; normalized design ->binary64',
                    longdouble_significand_bits=int(np.finfo(np.longdouble).nmant+1),
                    shape=[18504, FREE], arms=['raw', 'corrected'])
    if args.resume or args.verify:
        assert json.loads((OUT/'manifest.json').read_text()) == manifest
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        (OUT/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
    pilot_columns = [0,FREE//2,*range(FREE-4,FREE)]
    assert pilot_columns==pilot['columns'][args.level]
    indices = pilot_columns if args.pilot else list(range(FREE))
    work = []
    for i in indices:
        path, meta = OUT/f'column-{i}.npz', OUT/f'column-{i}.json'
        if args.resume and path.exists():
            record = json.loads(meta.read_text())
            assert record == dict(column=i, array_sha256=combined.digest(path))
        else:
            work.append(i)
    with mp.workdps(100):
        p0 = float(1+np.sqrt(1-.85**2))
        P, A = mp.mpf(p0), mp.mpf(float(.85))
        HORIZON = 1+mp.sqrt(1-A*A)
        COORDINATES = [(mp.mpf(float(p0/x)), mp.mpf(float(u))) for x, u in POINTS]
        OPERATORS = [[[mp.mpf(v) for v in row] for row in op] for op in data['operators']]
    print(f'Computing {len(work)} paired columns, retaining {len(indices)-len(work)} verified checkpoints', flush=True)
    with ProcessPoolExecutor(max_workers=32, mp_context=multiprocessing.get_context('fork')) as pool:
        for done, (i, raw, corrected) in enumerate(pool.map(column, work), 1):
            assert np.isfinite(raw).all() and np.isfinite(corrected).all()
            path = OUT/f'column-{i}.npz'
            if args.verify:
                with np.load(path) as saved:
                    assert np.array_equal(saved['raw'], raw) and np.array_equal(saved['corrected'], corrected), i
            else:
                with path.open('xb') as stream:
                    np.savez_compressed(stream, raw=raw, corrected=corrected)
                (OUT/f'column-{i}.json').write_text(json.dumps(dict(column=i, array_sha256=combined.digest(path)))+'\n')
            print(f'{done}/{len(work)} paired columns complete; column {i}', flush=True)
    if args.pilot:
        print('Full-grid six-column pilot complete; full assembly and action checks remain', flush=True)
        return
    scale = combined.pilot.physics.frame_scale(POINTS, 4, p0).astype(np.longdouble)
    norms = data['norms'].astype(np.longdouble)
    targets = data['targets'].astype(float)
    exact_rounded = np.array([[float(Fraction(v)) for v in row] for row in data['exact_targets']])
    assert np.array_equal(targets, exact_rounded)
    rhs = np.asarray((targets.astype(np.longdouble)*scale/norms).ravel(), dtype=float)
    arrays = dict(points=POINTS, norms=data['norms'], selected=data['selected'], rhs=rhs)
    for arm in ('raw', 'corrected'):
        product = np.stack([np.load(OUT/f'column-{i}.npz')[arm] for i in range(FREE)], axis=-1)
        arrays[f'{arm}_selected_products'] = product[data['selected']]
        weighted = (product*scale[:, :, None]/norms[None, :, None]).reshape(-1, FREE)
        columns = np.sqrt(np.sum(weighted**2, axis=0, dtype=np.longdouble))
        assert np.isfinite(weighted).all() and (columns > 0).all()
        arrays[f'{arm}_columns'] = columns
        arrays[f'{arm}_design'] = np.asarray(weighted/columns, dtype=float)
        del product, weighted
    result = dict(manifest=manifest, complete_columns=FREE,
                  column_hashes={f'column-{i}.npz':combined.digest(OUT/f'column-{i}.npz') for i in range(FREE)},
                  scope='Full paired raw/corrected HP native design assembly. Source/weights unchanged, separate norms. Not action-certified, rank-tested, fitted or physically qualified.')
    path = OUT/'design.npz'
    if args.verify:
        with np.load(path) as saved:
            assert set(saved.files) == set(arrays)
            for key, value in arrays.items():
                assert np.array_equal(saved[key], value), key
        result['array_sha256'] = combined.digest(path)
        assert json.loads((OUT/'report.json').read_text()) == result
    else:
        with path.open('xb') as stream:
            np.savez_compressed(stream, **arrays)
        result['array_sha256'] = combined.digest(path)
        (OUT/'report.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('manifest', 'column_hashes')}, indent=2), flush=True)


if __name__ == '__main__':
    main()
