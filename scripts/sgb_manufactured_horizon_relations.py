"""Separate kappa/omega diagnostic arms after manufactured nullness removal."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_manufactured_nullness_control as prior
from sgb_native_horizon import profiles,quantities
from sgb_nullness_profile import correction_jets
from sgb_kappa_profile import slope_jets
from sgb_omega_profile import omega_jets
from sgb_split_radial_design import digest

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-manufactured-horizon-relations-v1'
ARMS = ('null','null_kappa','null_omega','all')


def evaluate(task):
    label,us = task
    model = prior.prior
    physics = model.physics
    pairs,checks = {},{}
    for digits in (100,120):
        with mp.workdps(digits):
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            root,u = 1+mp.sqrt(1-a*a),mp.mpf(us)
            parameters = model.PARAMETERS[label]
            def error(r,v):
                return [h-t for h,t in zip(physics.jets(parameters,26,30,p/r,v,p),physics.jets(model.TARGET,26,30,p/r,v,p))]
            null,slope,omega,reference = profiles(error,a,root,u)
            def corrections(r):
                n = correction_jets(null,root,r)+[mp.mpf(0)]*18
                k = slope_jets(slope,root,r)+[mp.mpf(0)]*18
                w = omega_jets(omega,root,r)
                return dict(null=n,null_kappa=[x+y for x,y in zip(n,k)],
                            null_omega=[x+y for x,y in zip(n,w)],all=[x+y+z for x,y,z in zip(n,k,w)])
            boundary = error(root,u)
            original = quantities(boundary,a,root,u)
            boundary_errors = []
            for arm,correction in corrections(root).items():
                q = quantities([v+w for v,w in zip(boundary,correction)],a,root,u)
                expected_k = reference[1] if arm in ('null_kappa','all') else original[1]
                expected_w = reference[2] if arm in ('null_omega','all') else original[2]
                boundary_errors.extend((abs(q[0]),abs(q[1]-expected_k),abs(q[2]-expected_w)))
            data,transforms,roundtrips = {},[],[]
            for es in prior.base.OFFSETS:
                epsilon = mp.mpf(es)
                r = root*(1+epsilon)
                bg = list(map(mp.mpf,model.FN(a,r,u)))
                g = mp.matrix([[bg[4*i+j] for j in range(4)] for i in range(4)])
                delta,sigma = r*r-2*r+a*a,r*r+a*a*u*u
                J = mp.eye(4)
                J[0,1],J[3,1],J[2,2] = -(r*r+a*a)/delta,-a/delta,-mp.sqrt(1-u*u)
                exact = mp.matrix(4)
                exact[0,0] = -(1-2*r/sigma)
                exact[0,1] = exact[1,0] = 1
                exact[0,3] = exact[3,0] = -2*a*r*(1-u*u)/sigma
                exact[1,3] = exact[3,1] = -a*(1-u*u)
                exact[2,2] = sigma
                exact[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
                transforms.append(max(abs(v) for v in J.T*g*J-exact))
                mapping = np.asarray(model.MAP(a,r,u),dtype=object)
                scale = physics.frame_scale(np.array([[float(p/r),float(u)]]),4,float(p))[0]
                values = error(r,u)
                step = mp.power(10,-digits//2)
                arms = {}
                for arm,correction in corrections(r).items():
                    corrected = [v+w for v,w in zip(values,correction)]
                    h = [mp.fsum(mp.mpf(mapping[k,j])*corrected[j] for j in range(24)) for k in range(112)]
                    result = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    mixed = mp.matrix([[mp.im(result[i,j])/step for j in range(4)] for i in range(4)])
                    cov = mixed*g
                    ingoing = J.T*cov*J
                    roundtrips.append(max(abs(v) for v in (J.T**-1)*ingoing*(J**-1)-cov))
                    arms[arm] = dict(scaled_mixed=[mp.nstr(epsilon**2*mixed[b,c]*mp.mpf(float(w)),40) for (b,c),w in zip(physics.COMPONENTS,scale)],
                                     ingoing=[mp.nstr(v,40) for v in ingoing])
                data[es] = arms
            pairs[str(digits)] = data
            checks[str(digits)] = dict(boundary=mp.nstr(max(boundary_errors),30),metric=mp.nstr(max(transforms),30),roundtrip=mp.nstr(max(roundtrips),30))
    return dict(state=label,u=us,pairs=pairs,checks=checks,
                passed=pairs['100']==pairs['120'] and all(float(v)<1e-60 for c in checks.values() for v in c.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    source = json.loads((prior.OUT/'report.json').read_text())
    for name,value in source['hashes'].items():
        assert digest(ROOT/name)==value
    assert source['passed']
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=12,initializer=prior.base.setup.initialize) as pool:
        for i,row in enumerate(pool.map(evaluate,[(str(s),u) for s in range(4) for u in prior.base.setup.ANGLES])):
            path = OUT/f'case-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    old = {(r['offset'],r['u']):r for r in source['rows']}
    baseline_match = all(row['pairs'][d][e]['null']==old[e,row['u']]['pairs'][d][row['state']]['after']
                         for row in rows for d in ('100','120') for e in prior.base.OFFSETS)
    maxima = {arm:{e:max(abs(float(v)) for row in rows for v in row['pairs']['120'][e][arm]['ingoing'])
                   for e in prior.base.OFFSETS} for arm in ARMS}
    paths = [Path(__file__),Path(prior.__file__),prior.OUT/'report.json']+[ROOT/name for name in source['hashes']]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_native_horizon','sgb_kappa_profile','sgb_omega_profile')]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),null_arm_exact=baseline_match,ingoing_maxima=maxima,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='All4states,4fixed diagnostic arms,3angles,3exact-root offsets.Checked intended boundary relations,metric transform,roundtrip.100/12040digits.No global refit,posthoc selection or physical qualification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Separate horizon-relations replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed'] and baseline_match


if __name__=='__main__':
    main()
