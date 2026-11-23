"""Join provenance-checked HP operators and unchanged manufactured sources."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_native_boundary_basis_pilot as pilot
from sgb_angular_contracted_field import AngularField
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction
from sgb_split_radial_design import digest

ROOT = pilot.ROOT
OUT = ROOT/'data/derived/sgb-combined-native-operators-v1'
CACHES = [(ROOT/'data/derived'/folder, name) for folder, name in (
    ('sgb-original-high-precision-cache-v1', 'operators.npz'),
    ('sgb-added-local-cache-v1', 'local-operators.npz'),
    ('sgb-multiscale-local-cache-v1', 'local-operators.npz'))]
SOURCE = ROOT/'data/derived/sgb-manufactured-source-cache-v1'
DESIGN = ROOT/'data/derived/sgb-multiscale-design-v1'


def initialize(points, operators):
    global POINTS, OPERATORS
    POINTS, OPERATORS = points, operators
    pilot.initialize()


def evaluate(index):
    point = POINTS[index]
    pairs = {}
    for digits in (100, 120):
        with mp.workdps(digits):
            p0 = float(1+np.sqrt(1-.85**2))
            a, r, u, p = map(lambda v: mp.mpf(float(v)), (.85, p0/point[0], point[1], p0))
            root = 1+mp.sqrt(1-a*a)
            operator = [[mp.mpf(v) for v in row] for row in OPERATORS[index]]
            bg = list(map(mp.mpf, pilot.FN(a, r, u)))
            mapping = np.asarray(pilot.MAPPING(a, r, u), dtype=object)
            scale = pilot.physics.frame_scale(np.array([point]), 4, p0)[0]
            errors, rows = [], []
            for column in pilot.COLUMNS:
                parameters = pilot.TRANSFORM[:, column].tolist()
                raw = AngularField(parameters, 26, 30, p, u).jets(p/r)
                data = BoundaryProfiles(parameters, 26, 30, p, a, root).profiles(u)
                jets = [v+w for v, w in zip(raw, correction(data, root, r))]
                local = [mp.fsum(row[j]*jets[j] for j in range(24)) for row in operator]
                h = [mp.fsum(mp.mpf(mapping[i, j])*jets[j] for j in range(24)) for i in range(112)]
                step = mp.power(10, -digits//2)
                ricci = pilot.physics.mp_ricci([v+mp.j*step*w for v, w in zip(bg, h)])
                direct = [mp.im(ricci[b, c])/step for b, c in pilot.physics.COMPONENTS]
                fresh = [v*mp.mpf(float(s)) for v, s in zip(direct, scale)]
                cached = [v*mp.mpf(float(s)) for v, s in zip(local, scale)]
                errors.extend(abs(v-w)/(1+abs(w)) for v, w in zip(cached, fresh))
                rows.append(dict(column=column, direct=[mp.nstr(v, 40) for v in fresh],
                                 cached=[mp.nstr(v, 40) for v in cached]))
            pairs[str(digits)] = dict(rows=rows, closure=mp.nstr(max(errors), 30))
    return dict(index=int(index), point=list(point), pairs=pairs,
                passed=pairs['100']['rows'] == pairs['120']['rows'] and
                all(float(row['closure']) < 1e-60 for row in pairs.values()))


def checked_report(folder, name):
    report = json.loads((folder/'report.json').read_text())
    assert report.get('passed', True)
    for relative, expected in report['hashes'].items():
        assert digest(ROOT/relative) == expected
    if 'array_sha256' in report:
        assert digest(folder/name) == report['array_sha256']
    for relative, expected in report.get('point_hashes', {}).items():
        assert digest(folder/relative) == expected
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    for folder, name in CACHES+[(SOURCE, 'sources.npz'), (DESIGN, 'design.npz')]:
        checked_report(folder, name)
    caches = [np.load(folder/name) for folder, name in CACHES]
    assert [len(c['points']) for c in caches] == [1728, 261, 324]
    for i in range(324):
        record = json.loads((CACHES[2][0]/f'point-{i}.json').read_text())
        assert np.array_equal(caches[2]['operators'][i], np.array(record['corrected']['100']['operator']))
        assert np.array_equal(caches[2]['points'][i], record['point'])
    points = np.concatenate([c['points'] for c in caches])
    operators = np.concatenate([c['operators'] for c in caches])
    source = np.load(SOURCE/'sources.npz')
    design = np.load(DESIGN/'design.npz')
    assert points.shape == (2313, 2) and operators.shape == (2313, 8, 24)
    assert len(set(map(tuple, points))) == 2313
    assert np.array_equal(points, source['points']) and np.array_equal(points, design['points'])
    selected = design['selected']
    assert selected.shape == (19,)
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=19, initializer=initialize, initargs=(points, operators)) as pool:
        rows = list(pool.map(evaluate, selected))
    arrays = dict(points=points, operators=operators, targets=source['targets'],
                  exact_targets=source['exact_targets'], selected=selected, norms=design['norms'])
    paths = [Path(__file__), pilot.MAP]
    for folder, name in CACHES+[(SOURCE, 'sources.npz'), (DESIGN, 'design.npz')]:
        paths.extend((folder/name, folder/'report.json'))
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_native_boundary_basis_pilot',
        'sgb_angular_contracted_field', 'sgb_contracted_boundary', 'sgb_stable_boundary_profiles',
        'sgb_native_horizon', 'sgb_factored_infinity', 'sgb_spectral_precision_audit',
        'sgb_rotating_pilot', 'sgb_kerr_source', 'sgb_operator_precision_audit', 'sgb_rotating_decay_weights')]
    report = dict(rows=rows, passed=all(r['passed'] for r in rows), points=len(points),
                  source_arrays_unchanged=True, component_norms_unchanged=True,
                  max_scaled_closure=max(float(r['pairs'][d]['closure']) for r in rows for d in ('100', '120')),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Combined2313point HP operators with original direct manufactured source and exact rational source arrays unchanged. All coordinate ordering checked; native corrected actions at19 preexisting selected points x6 columns,100/120 digits and1e-60closure gate. Not full corrected design, rank, fit or independent physical validation.')
    path, data = OUT/'report.json', OUT/'operators.npz'
    if args.verify:
        if report['passed']:
            with np.load(data) as saved:
                assert set(saved.files) == set(arrays)
                for key, value in arrays.items():
                    assert np.array_equal(saved[key], value), key
            report['array_sha256'] = digest(data)
        assert json.loads(path.read_text()) == report
    else:
        if report['passed']:
            np.savez_compressed(data, **arrays)
            report['array_sha256'] = digest(data)
        path.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows', 'hashes')}, indent=2), flush=True)
    assert report['passed']


if __name__ == '__main__':
    main()
