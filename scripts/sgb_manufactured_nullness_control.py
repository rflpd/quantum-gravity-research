"""Nullness-only profile diagnostic with checked ingoing tensor transform."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_manufactured_boundary_attribution as base
from sgb_nullness_profile import correction_jets
from sgb_split_radial_design import digest

prior = base.prior
ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-manufactured-nullness-control-v1'


def evaluate(point):
    es,us = point
    physics = prior.physics
    pairs,checks = {},{}
    for digits in (100,120):
        with mp.workdps(digits):
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            root = 1+mp.sqrt(1-a*a)
            epsilon,u = mp.mpf(es),mp.mpf(us)
            r = root*(1+epsilon)
            bg = list(map(mp.mpf,prior.FN(a,r,u)))
            g = mp.matrix(4,4,bg[:16])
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
            transform_error = max(abs(v) for v in J.T*g*J-exact)
            mapping = np.asarray(prior.MAP(a,r,u),dtype=object)
            scale = physics.frame_scale(np.array([[float(p/r),float(u)]]),4,float(p))[0]
            target = physics.jets(prior.TARGET,26,30,p/r,u,p)
            target_h = physics.jets(prior.TARGET,26,30,p/root,u,p)
            step = mp.power(10,-digits//2)
            cases,roundtrips,nulls = {},[],[]
            def action(values):
                h = [mp.fsum(mp.mpf(mapping[k,j])*values[j] for j in range(24)) for k in range(112)]
                ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                mixed = mp.matrix([[mp.im(ricci[i,j])/step for j in range(4)] for i in range(4)])
                cov = mixed*g
                ingoing = J.T*cov*J
                roundtrips.append(max(abs(v) for v in (J.T**-1)*ingoing*(J**-1)-cov))
                return dict(scaled_mixed=[mp.nstr(epsilon**2*mixed[b,c]*mp.mpf(float(w)),40) for (b,c),w in zip(physics.COMPONENTS,scale)],
                            ingoing=[mp.nstr(v,40) for v in ingoing])
            for label,parameters in prior.PARAMETERS.items():
                error = [v-w for v,w in zip(physics.jets(parameters,26,30,p/r,u,p),target)]
                boundary = [v-w for v,w in zip(physics.jets(parameters,26,30,p/root,u,p),target_h)]
                kval = lambda v:a*a*(1-v*v)/(root*root+a*a*v*v)
                k,ku,kuu = kval(u),mp.diff(kval,u),mp.diff(kval,u,2)
                b = [2*boundary[6+j]-boundary[18+j] for j in (0,2,5)]
                defect = [-boundary[0]+k*b[0],-boundary[2]+ku*b[0]+k*b[1],
                          -boundary[5]+kuu*b[0]+2*ku*b[1]+k*b[2]]
                correction = correction_jets(defect,root,r)+[mp.mpf(0)]*18
                horizon_correction = correction_jets(defect,root,root)
                nulls.append(abs(-boundary[0]-horizon_correction[0]+k*b[0]))
                cases[label] = dict(defect=[mp.nstr(v,40) for v in defect],before=action(error),
                                    after=action([v+w for v,w in zip(error,correction)]))
            pairs[str(digits)] = cases
            checks[str(digits)] = dict(metric=mp.nstr(transform_error,30),roundtrip=mp.nstr(max(roundtrips),30),nullness=mp.nstr(max(nulls),30))
    return dict(offset=es,u=us,pairs=pairs,checks=checks,
                passed=pairs['100']==pairs['120'] and all(float(v)<1e-60 for c in checks.values() for v in c.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    source = json.loads((base.OUT/'report.json').read_text())
    for name,value in source['hashes'].items():
        assert digest(ROOT/name)==value
    assert source['passed']
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=9,initializer=base.setup.initialize) as pool:
        for i,row in enumerate(pool.map(evaluate,[(e,u) for e in base.OFFSETS for u in base.setup.ANGLES])):
            path = OUT/f'point-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    maxima = {label:{e:{arm:{key:max(abs(float(v)) for row in rows if row['offset']==e
                                     for v in row['pairs']['120'][label][arm][key]) for key in ('scaled_mixed','ingoing')}
                        for arm in ('before','after')} for e in base.OFFSETS} for label in ('0','1','2','3')}
    paths = [Path(__file__),Path(base.__file__),base.OUT/'report.json',ROOT/'scripts/sgb_nullness_profile.py']
    paths += [ROOT/name for name in source['hashes']]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),maxima=maxima,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Nullness-only diagnostic profile fixed by boundary defect.All4states retained.Exact-root metric/ingoing roundtrip/nullness gates1e-60;100/12040digits.Not global solution or invariant regularity proof.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Manufactured nullness control replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],state0=maxima['0'],state3=maxima['3']),indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
