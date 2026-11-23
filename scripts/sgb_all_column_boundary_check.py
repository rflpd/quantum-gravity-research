"""All-column sampled horizon audit; no global equation or fit certification."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_native_boundary_basis_pilot as pilot
from sgb_contracted_boundary import BoundaryProfiles
from sgb_native_horizon import quantities
from sgb_stable_boundary_profiles import correction
from sgb_split_radial_design import digest

OUT = pilot.ROOT/'data/derived/sgb-all-column-boundary-check-v1'
PREVIOUS = pilot.ROOT/'data/derived/sgb-contracted-boundary-check-v1/report.json'


def initialize():
    global TRANSFORM
    TRANSFORM = np.load(pilot.MAP)['rounded']


def evaluate(column):
    parameters = TRANSFORM[:, column].tolist()
    records, vectors = {}, {}
    for digits in (100, 120):
        with mp.workdps(digits):
            a = mp.mpf(float(.85))
            p = mp.mpf(float(1+np.sqrt(1-.85**2)))
            root = 1+mp.sqrt(1-a*a)
            cache = BoundaryProfiles(parameters, 26, 30, p, a, root)
            native = lambda u: pilot.physics.jets(parameters, 26, 30, p/root, u, p)
            reference = quantities(native(mp.mpf(0)), a, root, mp.mpf(0))
            raw_errors, boundary_errors, vector = [], [], []
            for us in pilot.ANGLES:
                u = mp.mpf(us)
                raw = native(u)
                original = quantities(raw, a, root, u)
                contracted = [v[0] for v in cache.quantities(u)]
                raw_errors.extend(abs(v-w)/(1+abs(v)) for v, w in zip(original, contracted))
                profiles = cache.profiles(u)
                add = correction(profiles, root, root)
                corrected = [v+w for v, w in zip(raw, add)]
                boundary = quantities(corrected, a, root, u)
                boundary_errors.extend((abs(boundary[0]), abs(boundary[1]-reference[1]), abs(boundary[2]-reference[2])))
                vector.extend(add)
                vector.extend(corrected)
            vectors[digits] = [mp.mpf(v) for v in vector]
            records[str(digits)] = dict(raw_quantity_error=mp.nstr(max(raw_errors), 30),
                                        boundary_error=mp.nstr(max(boundary_errors), 30))
    with mp.workdps(120):
        precision = max(abs(v-w)/(1+abs(w)) for v, w in zip(vectors[100], vectors[120]))
        passed = precision < mp.mpf('1e-70') and all(
            mp.mpf(r['raw_quantity_error']) < mp.mpf('1e-70') and
            mp.mpf(r['boundary_error']) < mp.mpf('1e-60') for r in records.values())
    return dict(column=column, checks=records, precision_error=mp.nstr(precision, 30), passed=bool(passed))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    previous = json.loads(PREVIOUS.read_text())
    assert previous['passed']
    for name, value in previous['hashes'].items():
        assert digest(pilot.ROOT/name) == value
    metadata = json.loads((pilot.MAP.parent/'report.json').read_text())
    assert digest(pilot.MAP) == metadata['array_sha256']
    count = np.load(pilot.MAP)['rounded'].shape[1]
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32, initializer=initialize) as pool:
        for row in pool.map(evaluate, range(count)):
            rows.append(row)
            if len(rows) % 100 == 0:
                print(f'{len(rows)}/{count} columns', flush=True)
    paths = [Path(__file__), PREVIOUS, pilot.MAP, pilot.MAP.parent/'report.json']
    paths += [pilot.ROOT/'scripts'/f'{name}.py' for name in (
        'sgb_contracted_boundary', 'sgb_native_boundary_basis_pilot', 'sgb_native_horizon',
        'sgb_stable_boundary_profiles', 'sgb_factored_fit_probes',
        'sgb_factored_infinity', 'sgb_spectral_precision_audit')]
    report = dict(rows=rows, passed=all(r['passed'] for r in rows), columns=count,
                  angles=list(pilot.ANGLES), workers=32,
                  gates=dict(raw_quantity_error='1e-70', precision_error='1e-70', boundary_error='1e-60'),
                  maxima=dict(precision_error=max(float(r['precision_error']) for r in rows),
                              **{key:max(float(r['checks'][d][key]) for r in rows for d in ('100', '120'))
                                 for key in ('raw_quantity_error', 'boundary_error')}),
                  hashes={str(p.relative_to(pilot.ROOT)):digest(p) for p in paths},
                  scope='All map columns, three fixed pilot angles at the exact horizon. Original field evaluator cross-check and 100/120 precision stability. Not all-angle, global equation, rank, fit or physical certification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == report
    else:
        path.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows', 'hashes')}, indent=2), flush=True)
    assert report['passed']


if __name__ == '__main__':
    main()
