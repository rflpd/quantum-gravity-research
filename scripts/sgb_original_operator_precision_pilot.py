"""Fixed original-grid operator audit for native corrected field assembly."""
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
OUT = ROOT/'data/derived/sgb-original-operator-precision-pilot-v1'
OLD = ROOT/'data/derived/sgb-angular-density-cache-v1/operators.npz'
PREVIOUS = ROOT/'data/derived/sgb-angular-contracted-check-v1/report.json'
INDICES = (0, 35, 864, 899, 1692, 1727)


def evaluate(index):
    with np.load(OLD) as old:
        point = old['points'][index]
        old_operator = np.array([old['operators'][index, b, c] for b, c in pilot.physics.COMPONENTS])
    p0 = float(1+np.sqrt(1-.85**2))
    pairs, vectors = {}, {}
    for digits in (100, 120):
        with mp.workdps(digits):
            a, r, u, p = map(lambda v: mp.mpf(float(v)), (.85, p0/point[0], point[1], p0))
            root = 1+mp.sqrt(1-a*a)
            bg = list(map(mp.mpf, pilot.FN(a, r, u)))
            mapping = np.asarray(pilot.MAPPING(a, r, u), dtype=object)
            step = mp.power(10, -digits//2)
            def action(h):
                ricci = pilot.physics.mp_ricci([v+mp.j*step*w for v, w in zip(bg, h)])
                return [mp.im(ricci[b, c])/step for b, c in pilot.physics.COMPONENTS]
            columns = [action([mp.mpf(mapping[i, j]) for i in range(112)]) for j in range(24)]
            operator = [[columns[j][i] for j in range(24)] for i in range(8)]
            scale = pilot.physics.frame_scale(np.array([point]), 4, p0)[0]
            closure, old_errors, actions = [], [], []
            for column in pilot.COLUMNS:
                parameters = pilot.TRANSFORM[:, column].tolist()
                raw = AngularField(parameters, 26, 30, p, u).jets(p/r)
                profiles = BoundaryProfiles(parameters, 26, 30, p, a, root).profiles(u)
                jets = [v+w for v, w in zip(raw, correction(profiles, root, r))]
                h = [mp.fsum(mp.mpf(mapping[i, j])*jets[j] for j in range(24)) for i in range(112)]
                direct = action(h)
                local = [mp.fsum(operator[i][j]*jets[j] for j in range(24)) for i in range(8)]
                prior = [mp.fsum(mp.mpf(float(old_operator[i, j]))*jets[j] for j in range(24)) for i in range(8)]
                fresh = [v*mp.mpf(float(s)) for v, s in zip(direct, scale)]
                closure.extend(abs((v-w)*mp.mpf(float(s)))/(1+abs(f))
                               for v, w, s, f in zip(local, direct, scale, fresh))
                old_errors.extend(abs((v-w)*mp.mpf(float(s))) for v, w, s in zip(prior, direct, scale))
                actions.append(dict(column=column, direct_scaled=[mp.nstr(v, 75) for v in fresh],
                                    old_scaled_difference=[mp.nstr((v-w)*mp.mpf(float(s)), 75)
                                                           for v, w, s in zip(prior, direct, scale)]))
            old_coefficient_error = max(abs(mp.mpf(float(old_operator[i, j]))-operator[i][j])/(1+abs(operator[i][j]))
                                        for i in range(8) for j in range(24))
            vectors[digits] = [v for row in operator for v in row]
            pairs[str(digits)] = dict(operator=[[mp.nstr(v, 80) for v in row] for row in operator],
                                      actions=actions, closure=mp.nstr(max(closure), 30),
                                      old_action_error=mp.nstr(max(old_errors), 30),
                                      old_coefficient_error=mp.nstr(old_coefficient_error, 30))
    with mp.workdps(120):
        precision = max(abs(v-w)/(1+abs(w)) for v, w in zip(vectors[100], vectors[120]))
        passed = precision < mp.mpf('1e-65') and all(mp.mpf(row['closure']) < mp.mpf('1e-65') for row in pairs.values())
    return dict(index=index, point=list(point), pairs=pairs,
                precision_error=mp.nstr(precision, 30), passed=bool(passed))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    for path in (PREVIOUS, OLD.parent/'report.json', pilot.OUT/'report.json'):
        report = json.loads(path.read_text())
        assert report.get('passed', True)
        for name, value in report['hashes'].items():
            assert digest(ROOT/name) == value
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=6, initializer=pilot.initialize) as pool:
        rows = list(pool.map(evaluate, INDICES))
    paths = [Path(__file__), PREVIOUS, OLD, OLD.parent/'report.json', pilot.OUT/'report.json', pilot.MAP]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_angular_contracted_field', 'sgb_contracted_boundary',
        'sgb_native_boundary_basis_pilot', 'sgb_stable_boundary_profiles', 'sgb_rotating_pilot',
        'sgb_kerr_source', 'sgb_operator_precision_audit', 'sgb_rotating_decay_weights')]
    report = dict(rows=rows, passed=all(r['passed'] for r in rows), indices=list(INDICES),
                  gates=dict(precision='1e-65', scaled_action_closure='1e-65'),
                  maxima=dict(precision_error=max(float(r['precision_error']) for r in rows),
                              **{key:max(float(r['pairs'][d][key]) for r in rows for d in ('100', '120'))
                                 for key in ('closure', 'old_action_error', 'old_coefficient_error')}),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Six original-grid points, all 24 operator columns, six corrected map directions. Unmasked dual-precision operators and fresh geometry action closure. Old float operator differences diagnostic only; no global cache, matrix or physical fit.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == report
    else:
        path.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows', 'hashes')}, indent=2), flush=True)
    assert report['passed']


if __name__ == '__main__':
    main()
