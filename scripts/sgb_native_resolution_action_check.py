"""Fresh raw/corrected action and storage checks for fixed pilot columns."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_native_resolution_design as design
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = design.ROOT
BASE_OUT = ROOT/'data/derived/sgb-native-resolution-action-check-v1'
OUT = BASE_OUT
pilot = design.combined.pilot


def initialize(level):
    global DATA, PRODUCTS, N, LMAX, COLUMNS, TRANSFORM, FN, MAPPING
    design.OUT = design.BASE_OUT/level
    manifest = json.loads((design.OUT/'manifest.json').read_text())
    N, LMAX = manifest['n'], manifest['lmax']
    free = manifest['shape'][1]
    COLUMNS = [0,free//2,*range(free-4,free)]
    TRANSFORM = np.load(design.maps.OUT/level/'transform.npz')['rounded']
    FN,MAPPING = pilot.physics.metric_function(),pilot.physics.local_maps()[0]
    with np.load(design.combined.OUT/'operators.npz') as saved:
        DATA = {key:saved[key] for key in ('points','operators')}
    PRODUCTS = {}
    for column in COLUMNS:
        with np.load(design.OUT/f'column-{column}.npz') as saved:
            PRODUCTS[column] = {key:saved[key] for key in saved.files}


def evaluate(index):
    point = DATA['points'][index]
    operators = DATA['operators'][index]
    pairs, checks = {}, {}
    for digits in (100, 120):
        with mp.workdps(digits):
            p0 = float(1+np.sqrt(1-.85**2))
            a, r, u, p = map(lambda v:mp.mpf(float(v)), (.85, p0/point[0], point[1], p0))
            root = 1+mp.sqrt(1-a*a)
            bg = list(map(mp.mpf, FN(a, r, u)))
            mapping = np.asarray(MAPPING(a, r, u), dtype=object)
            operator = [[mp.mpf(v) for v in row] for row in operators]
            scale = pilot.physics.frame_scale(np.array([point]), 4, p0)[0]
            closure, rounding, rows = [], [], []
            for column in COLUMNS:
                parameters = TRANSFORM[:, column].tolist()
                raw = pilot.physics.jets(parameters, N, LMAX, p/r, u, p)
                profiles = BoundaryProfiles(parameters, N, LMAX, p, a, root).profiles(u)
                corrected = [v+w for v,w in zip(raw, correction(profiles, root, r))]
                for arm, jets in (('raw', raw), ('corrected', corrected)):
                    h = [mp.fsum(mp.mpf(mapping[i,j])*jets[j] for j in range(24)) for i in range(112)]
                    step = mp.power(10, -digits//2)
                    ricci = pilot.physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    direct = [mp.im(ricci[b,c])/step for b,c in pilot.physics.COMPONENTS]
                    local = [mp.fsum(v*w for v,w in zip(row,jets)) for row in operator]
                    fresh = [v*mp.mpf(float(s)) for v,s in zip(direct,scale)]
                    cached = [v*mp.mpf(float(s)) for v,s in zip(local,scale)]
                    stored = []
                    for value, s in zip(PRODUCTS[column][arm][index],scale):
                        num, den = value.as_integer_ratio()
                        stored.append(mp.mpf(num)/den*mp.mpf(float(s)))
                    closure.extend(abs(v-w)/(1+abs(w)) for v,w in zip(cached,fresh))
                    rounding.extend(abs(v-w)/(1+abs(w)) for v,w in zip(stored,fresh))
                    rows.append(dict(column=column,arm=arm,direct=[mp.nstr(v,40) for v in fresh]))
            pairs[str(digits)] = rows
            checks[str(digits)] = dict(closure=mp.nstr(max(closure),30),storage_error=mp.nstr(max(rounding),30))
    return dict(index=int(index),pairs=pairs,checks=checks,
                passed=pairs['100']==pairs['120'] and all(float(v['closure'])<1e-60 and
                float(v['storage_error'])<1e-17 for v in checks.values()))


def main():
    global OUT, COLUMNS
    parser = argparse.ArgumentParser()
    parser.add_argument('--level',choices=('low','high'),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    OUT = BASE_OUT/args.level
    design.OUT = design.BASE_OUT/args.level
    manifest = json.loads((design.OUT/'manifest.json').read_text())
    assert manifest['level']==args.level
    protocol = json.loads(design.PROTOCOL.read_text())
    assert manifest['n']==protocol['levels'][args.level]['n'] and manifest['lmax']==protocol['levels'][args.level]['lmax']
    free = manifest['shape'][1]
    COLUMNS = [0,free//2,*range(free-4,free)]
    assert COLUMNS==json.loads(design.PILOT.read_text())['columns'][args.level]
    for name,value in manifest['hashes'].items():
        assert design.combined.digest(ROOT/name)==value
    for column in COLUMNS:
        path = design.OUT/f'column-{column}.npz'
        assert json.loads(path.with_suffix('.json').read_text()) == dict(column=column,array_sha256=design.combined.digest(path))
    selected = np.load(design.combined.OUT/'operators.npz')['selected']
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=19,initializer=initialize,initargs=(args.level,)) as pool:
        rows = list(pool.map(evaluate,selected))
    paths = [Path(__file__),design.OUT/'manifest.json']
    paths += [design.OUT/f'column-{column}.npz' for column in COLUMNS]
    report = dict(level=args.level,rows=rows,passed=all(r['passed'] for r in rows),
                  gates=dict(closure='1e-60',storage_error='1e-17'),
                  maxima={key:max(float(r['checks'][d][key]) for r in rows for d in ('100','120'))
                          for key in ('closure','storage_error')},
                  hashes={str(p.relative_to(ROOT)):design.combined.digest(p) for p in paths},
                  scope='19 fixed points x6columns x2arms. Fresh100/120geometry actions with original field evaluator; high-precision closure and exact-ratio longdouble storage check. Not all-column matrix or fit certification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
