"""Compare contracted profiles with the unchanged native pilot and replay."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_native_boundary_basis_pilot as pilot
from sgb_contracted_boundary import BoundaryProfiles
from sgb_split_radial_design import digest

OUT = pilot.ROOT/'data/derived/sgb-contracted-boundary-check-v1'


def evaluate(task):
    column, us = task
    def profiles(evaluate_field, a, root, u):
        p = mp.mpf(float(1+np.sqrt(1-.85**2)))
        return BoundaryProfiles(pilot.TRANSFORM[:, column].tolist(), 26, 30, p, a, root).profiles(u)
    pilot.profiles = profiles
    row = pilot.evaluate(task)
    index = list((c, u) for c in pilot.COLUMNS for u in pilot.ANGLES).index(task)
    original = json.loads((pilot.OUT/f'case-{index}.json').read_text())
    row['matches_original_arrays'] = row['pairs'] == original['pairs']
    row['passed'] = row['passed'] and row['matches_original_arrays']
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    previous = json.loads((pilot.OUT/'report.json').read_text())
    assert previous['passed']
    for name, value in previous['hashes'].items():
        assert digest(pilot.ROOT/name) == value
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=18, initializer=pilot.initialize) as pool:
        rows = list(pool.map(evaluate, [(c, u) for c in pilot.COLUMNS for u in pilot.ANGLES]))
    paths = [Path(__file__), Path(__file__).with_name('sgb_contracted_boundary.py'), pilot.OUT/'report.json']
    paths += [pilot.OUT/f'case-{i}.json' for i in range(18)]
    report = dict(rows=rows, passed=all(r['passed'] for r in rows),
                  hashes={str(p.relative_to(pilot.ROOT)): digest(p) for p in paths},
                  scope='Same 54 pilot combinations, 100/120 digits; exact 40-digit array comparison. Not a full design, fit, or independent physical validation.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == report
    else:
        path.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'], cases=len(rows), replay=args.verify)), flush=True)
    assert report['passed']


if __name__ == '__main__':
    main()
