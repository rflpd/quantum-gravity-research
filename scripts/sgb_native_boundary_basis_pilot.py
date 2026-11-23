"""Bounded native corrected-basis pilot; no global design or solve."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_factored_fit_probes as physics
from sgb_native_horizon import profiles,quantities
from sgb_stable_boundary_profiles import correction
from sgb_split_design_fit_v2 import MAP
from sgb_split_radial_design import digest

ROOT = physics.ROOT
OUT = ROOT/'data/derived/sgb-native-boundary-basis-pilot-v1'
CONTRACT = ROOT/'data/derived/sgb-stable-boundary-profile-check-v2/report.json'
COLUMNS = (0,771,1539,1540,1541,1542)
ANGLES = ('.173','.683','.9983')
RATIOS = ('1.0000001','2','10')


def initialize():
    global TRANSFORM,FN,MAPPING
    TRANSFORM = np.load(MAP)['rounded']
    FN,MAPPING = physics.metric_function(),physics.local_maps()[0]


def evaluate(task):
    column,us = task
    parameters = TRANSFORM[:,column].tolist()
    pairs,checks = {},{}
    for digits in (100,120):
        with mp.workdps(digits):
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            root,u = 1+mp.sqrt(1-a*a),mp.mpf(us)
            native = lambda r,v:physics.jets(parameters,26,30,p/r,v,p)
            data = profiles(native,a,root,u)
            raw_h = native(root,u)
            corrected_h = [v+w for v,w in zip(raw_h,correction(data,root,root))]
            boundary = quantities(corrected_h,a,root,u)
            boundary_error = max(abs(boundary[0]),abs(boundary[1]-data[3][1]),abs(boundary[2]-data[3][2]))
            rows,errors = [],[]
            for rs in RATIOS:
                r = root*mp.mpf(rs)
                raw = native(r,u)
                add = correction(data,root,r)
                corrected = [v+w for v,w in zip(raw,add)]
                bg = list(map(mp.mpf,FN(a,r,u)))
                mapping = np.asarray(MAPPING(a,r,u),dtype=object)
                scale = physics.frame_scale(np.array([[float(p/r),float(u)]]),4,float(p))[0]
                step = mp.power(10,-digits//2)
                def action(values):
                    h = [mp.fsum(mp.mpf(mapping[k,j])*values[j] for j in range(24)) for k in range(112)]
                    ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    return [mp.im(ricci[b,c])/step*mp.mpf(float(w)) for (b,c),w in zip(physics.COMPONENTS,scale)]
                full,original,added = action(corrected),action(raw),action(add)
                errors.extend(abs(f-o-d) for f,o,d in zip(full,original,added))
                rows.append(dict(radius_ratio=rs,raw_jets=[mp.nstr(v,40) for v in raw],
                                 corrected_jets=[mp.nstr(v,40) for v in corrected],
                                 action=[mp.nstr(v,40) for v in full],correction_action=[mp.nstr(v,40) for v in added]))
            pairs[str(digits)] = rows
            checks[str(digits)] = dict(boundary=mp.nstr(boundary_error,30),action_linearity=mp.nstr(max(errors),30))
    return dict(column=column,u=us,pairs=pairs,checks=checks,
                passed=pairs['100']==pairs['120'] and all(float(v)<1e-60 for c in checks.values() for v in c.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    contract = json.loads(CONTRACT.read_text())
    metadata = json.loads((MAP.parent/'report.json').read_text())
    for report in (contract,metadata):
        for name,value in report['hashes'].items():
            assert digest(ROOT/name)==value
    assert contract['passed'] and metadata['rounded']['passed']
    assert digest(MAP)==metadata['array_sha256']
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=18,initializer=initialize) as pool:
        for i,row in enumerate(pool.map(evaluate,[(c,u) for c in COLUMNS for u in ANGLES])):
            path = OUT/f'case-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    paths = [Path(__file__),MAP,MAP.parent/'report.json',CONTRACT]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_fit_probes','sgb_factored_infinity','sgb_native_horizon','sgb_stable_boundary_profiles','sgb_rotating_pilot','sgb_kerr_source','sgb_operator_precision_audit','sgb_rotating_decay_weights','sgb_spectral_precision_audit')]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),columns=list(COLUMNS),radius_ratios=list(RATIOS),
                  maxima={key:max(float(r['checks'][d][key]) for r in rows for d in ('100','120')) for key in ('boundary','action_linearity')},
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Six preselected map columns,3angles,3radii. Native stable correction at exact horizon;100/12040digit action/jet agreement and1e-60boundary/linearity gates. Not all-column certification,global corrected matrix or fit.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Native corrected-basis pilot replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
