"""Check cached field and boundary evaluation against the original pilot."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_native_boundary_basis_pilot as pilot
from sgb_angular_contracted_field import AngularField
from sgb_contracted_boundary import BoundaryProfiles
from sgb_split_radial_design import digest

OUT = pilot.ROOT/'data/derived/sgb-angular-contracted-check-v1'
PREVIOUS = pilot.ROOT/'data/derived/sgb-all-column-boundary-check-v1/report.json'


def evaluate(task):
    column, us = task
    parameters = pilot.TRANSFORM[:, column].tolist()
    fields = {}
    original_jets, original_profiles = pilot.physics.jets, pilot.profiles
    def jets(values, n, lmax, x, u, p):
        assert values == parameters
        key = (mp.mp.prec, n, lmax, u._mpf_, p._mpf_)
        if key not in fields:
            fields[key] = AngularField(values, n, lmax, p, u)
        return fields[key].jets(x)
    def profiles(evaluate_field, a, root, u):
        p = mp.mpf(float(1+np.sqrt(1-.85**2)))
        return BoundaryProfiles(parameters, 26, 30, p, a, root).profiles(u)
    try:
        pilot.physics.jets, pilot.profiles = jets, profiles
        row = pilot.evaluate(task)
    finally:
        pilot.physics.jets, pilot.profiles = original_jets, original_profiles
    index = [(c, u) for c in pilot.COLUMNS for u in pilot.ANGLES].index(task)
    original = json.loads((pilot.OUT/f'case-{index}.json').read_text())
    row['matches_original_arrays'] = row['pairs'] == original['pairs']
    with mp.workdps(100):
        cache = AngularField(parameters, 26, 30, mp.mpf(2), mp.mpf(us))
    with mp.workdps(120):
        try:
            cache.jets(mp.mpf('.5'))
        except ValueError:
            row['precision_guard'] = True
        else:
            row['precision_guard'] = False
    row['passed'] = row['passed'] and row['matches_original_arrays'] and row['precision_guard']
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    for path in (PREVIOUS, pilot.OUT/'report.json'):
        report = json.loads(path.read_text())
        assert report['passed']
        for name, value in report['hashes'].items():
            assert digest(pilot.ROOT/name) == value
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=18, initializer=pilot.initialize) as pool:
        rows = list(pool.map(evaluate, [(c, u) for c in pilot.COLUMNS for u in pilot.ANGLES]))
    paths = [Path(__file__), Path(__file__).with_name('sgb_angular_contracted_field.py'), PREVIOUS, pilot.OUT/'report.json']
    paths += [pilot.OUT/f'case-{i}.json' for i in range(18)]
    report = dict(rows=rows, passed=all(r['passed'] for r in rows),
                  hashes={str(p.relative_to(pilot.ROOT)):digest(p) for p in paths},
                  scope='Angular-contracted field plus contracted horizon profiles; same 54 original pilot combinations and 100/120 precision levels, 40-digit exact array comparison. Not a global matrix or fit.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == report
    else:
        path.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'], cases=len(rows), replay=args.verify)), flush=True)
    assert report['passed']


if __name__ == '__main__':
    main()
