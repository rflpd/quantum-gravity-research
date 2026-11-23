"""Cross-check native fields and horizon corrections at both new degrees."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_native_resolution_maps as maps
import sgb_native_boundary_basis_pilot as base
from sgb_angular_contracted_field import AngularField
from sgb_contracted_boundary import BoundaryProfiles
from sgb_native_horizon import profiles,quantities
from sgb_stable_boundary_profiles import correction

ROOT = maps.ROOT
OUT = ROOT/'data/derived/sgb-native-resolution-pilot-v1'
PROTOCOL = ROOT/'docs/sgb_native_resolution_pilot_protocol.json'


def initialize():
    global TRANSFORMS,LEVELS,FN,MAPPING,RULE
    RULE = json.loads(PROTOCOL.read_text())
    LEVELS = json.loads(maps.PROTOCOL.read_text())['levels']
    TRANSFORMS = {level:np.load(maps.OUT/level/'transform.npz')['rounded'] for level in RULE['levels']}
    FN,MAPPING = base.physics.metric_function(),base.physics.local_maps()[0]


def evaluate(task):
    level,column,us = task
    n,lmax = LEVELS[level]['n'],LEVELS[level]['lmax']
    parameters = TRANSFORMS[level][:,column].tolist()
    pairs,checks = {},{}
    for digits in (100,120):
        with mp.workdps(digits):
            a,p,u = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2))),mp.mpf(us)
            root = 1+mp.sqrt(1-a*a)
            native = lambda r,v:base.physics.jets(parameters,n,lmax,p/r,v,p)
            reference = profiles(native,a,root,u)
            fast = BoundaryProfiles(parameters,n,lmax,p,a,root).profiles(u)
            field = AngularField(parameters,n,lmax,p,u)
            raw_h = native(root,u)
            boundary = quantities([v+w for v,w in zip(raw_h,correction(fast,root,root))],a,root,u)
            boundary_error = max(abs(boundary[0]),abs(boundary[1]-reference[3][1]),abs(boundary[2]-reference[3][2]))
            rows,jet_errors,action_errors,linearity = [],[],[],[]
            for rs in RULE['radius_ratios']:
                r = root*mp.mpf(rs)
                raw = native(r,u)
                fast_raw = field.jets(p/r)
                add = correction(fast,root,r)
                corrected = [v+w for v,w in zip(fast_raw,add)]
                ref_corrected = [v+w for v,w in zip(raw,correction(reference,root,r))]
                jet_errors.extend(abs(v-w) for v,w in zip(raw,fast_raw))
                jet_errors.extend(abs(v-w) for v,w in zip(ref_corrected,corrected))
                bg = list(map(mp.mpf,FN(a,r,u)))
                mapping = np.asarray(MAPPING(a,r,u),dtype=object)
                scale = base.physics.frame_scale(np.array([[float(p/r),float(u)]]),4,float(p))[0]
                step = mp.power(10,-digits//2)
                def action(values):
                    h = [mp.fsum(mp.mpf(mapping[i,j])*values[j] for j in range(24)) for i in range(112)]
                    ricci = base.physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    return [mp.im(ricci[b,c])/step*mp.mpf(float(s)) for (b,c),s in zip(base.physics.COMPONENTS,scale)]
                original,full,added,ref_full = action(raw),action(corrected),action(add),action(ref_corrected)
                linearity.extend(abs(f-o-d) for f,o,d in zip(full,original,added))
                action_errors.extend(abs(v-w) for v,w in zip(full,ref_full))
                record = dict(radius_ratio=rs)
                for name,values in (('raw',raw),('fast_raw',fast_raw),('corrected',corrected),
                                    ('reference_corrected',ref_corrected),('raw_action',original),
                                    ('corrected_action',full),('reference_action',ref_full),('correction_action',added)):
                    record[name] = [mp.nstr(mp.mpf(v),40) for v in values]
                rows.append(record)
            pairs[str(digits)] = rows
            checks[str(digits)] = {key:mp.nstr(value,30) for key,value in
                                   dict(boundary=boundary_error,jets=max(jet_errors),actions=max(action_errors),linearity=max(linearity)).items()}
    agreement = all(row['raw']==row['fast_raw'] and row['corrected']==row['reference_corrected'] and
                    row['corrected_action']==row['reference_action'] for values in pairs.values() for row in values)
    return dict(level=level,column=column,u=us,pairs=pairs,checks=checks,reference_agreement=agreement,
                passed=agreement and pairs['100']==pairs['120'] and all(float(v)<1e-60 for row in checks.values() for v in row.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    rule = json.loads(PROTOCOL.read_text())
    assert rule['levels']==['low','high'] and rule['precision_digits']==[100,120]
    assert rule['saved_digits']==40 and rule['absolute_check_gate']=='1e-60'
    paths,tasks,columns = [Path(__file__),PROTOCOL,maps.PROTOCOL],[],{}
    for level in rule['levels']:
        directory = maps.OUT/level
        metadata = json.loads((directory/'report.json').read_text())
        replay = json.loads((directory/'replay.json').read_text())
        assert metadata['passed'] and replay['passed'] and replay['observed']==metadata
        for name,value in metadata['hashes'].items():
            assert maps.digest(ROOT/name)==value
        assert maps.digest(directory/'transform.npz')==metadata['array_sha256']
        free = metadata['shape'][1]
        selected = [0,free//2,*range(free-4,free)]
        columns[level] = selected
        tasks.extend((level,column,u) for column in selected for u in rule['u_decimal'])
        paths.extend(directory/name for name in ('report.json','replay.json','transform.npz'))
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32,initializer=initialize) as pool:
        for i,row in enumerate(pool.map(evaluate,tasks)):
            path = OUT/f'case-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
            if (i+1)%6==0:
                print(f'{i+1}/{len(tasks)} column/angle cases',flush=True)
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_native_boundary_basis_pilot','sgb_angular_contracted_field',
        'sgb_contracted_boundary','sgb_native_horizon','sgb_stable_boundary_profiles','sgb_factored_fit_probes',
        'sgb_factored_infinity','sgb_spectral_precision_audit','sgb_rotating_pilot','sgb_kerr_source',
        'sgb_operator_precision_audit','sgb_rotating_decay_weights')]
    report = dict(rows=rows,columns=columns,passed=all(r['passed'] for r in rows),
                  failed_cases=[i for i,r in enumerate(rows) if not r['passed']],
                  maxima={level:{key:max(float(r['checks'][d][key]) for r in rows if r['level']==level for d in ('100','120'))
                                 for key in ('boundary','jets','actions','linearity')} for level in rule['levels']},
                  hashes={str(p.relative_to(ROOT)):maps.digest(p) for p in paths},
                  scope='Six fixed columns per resolution,three angles,three radii; original differentiating field/profile evaluator versus cached evaluation and fresh geometry actions.100/12040digits,1e-60absolute gates. Not all-column certification, matrix assembly, fitting or convergence.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
