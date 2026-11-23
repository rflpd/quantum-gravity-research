"""Exact-root boundary-profile attribution of manufactured projection error."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_manufactured_horizon_sequence as setup
from sgb_split_radial_design import digest

prior = setup.prior
ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-manufactured-boundary-attribution-v1'
OFFSETS = ('1e-5','1e-7','1e-9')


def evaluate(point):
    es,us = point
    physics = prior.physics
    pairs,closures = {},{}
    for digits in (100,120):
        with mp.workdps(digits):
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            horizon = 1+mp.sqrt(1-a*a)
            epsilon,u = mp.mpf(es),mp.mpf(us)
            r = horizon*(1+epsilon)
            x,xh = p/r,p/horizon
            background = list(map(mp.mpf,prior.FN(a,r,u)))
            mapping = np.asarray(prior.MAP(a,r,u),dtype=object)
            scale = physics.frame_scale(np.array([[float(x),float(u)]]),4,float(p))[0]
            target = physics.jets(prior.TARGET,26,30,x,u,p)
            target_h = physics.jets(prior.TARGET,26,30,xh,u,p)
            step = mp.power(10,-digits//2)
            def action(values):
                h = [mp.fsum(mp.mpf(mapping[k,j])*values[j] for j in range(24)) for k in range(112)]
                result = physics.mp_ricci([v+mp.j*step*w for v,w in zip(background,h)])
                return [mp.im(result[b,c])/step*mp.mpf(float(w)) for (b,c),w in zip(physics.COMPONENTS,scale)]
            cases,errors = {},[]
            for label,parameters in prior.PARAMETERS.items():
                delta = [v-w for v,w in zip(physics.jets(parameters,26,30,x,u,p),target)]
                boundary = [v-w for v,w in zip(physics.jets(parameters,26,30,xh,u,p),target_h)]
                frozen = [v if j%6 in (0,2,5) else mp.mpf(0) for j,v in enumerate(boundary)]
                full,profile,remainder = action(delta),action(frozen),action([v-w for v,w in zip(delta,frozen)])
                errors.extend(abs(v-w-z) for v,w,z in zip(full,profile,remainder))
                cases[label] = {name:[mp.nstr(epsilon**2*v,40) for v in values]
                                for name,values in (('full',full),('boundary',profile),('remainder',remainder))}
            pairs[str(digits)] = cases
            closures[str(digits)] = mp.nstr(max(errors),40)
    return dict(offset=es,u=us,pairs=pairs,closures=closures,
                passed=pairs['100']==pairs['120'] and all(float(v)<1e-50 for v in closures.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((setup.CONTROL/'report.json').read_text())
    for name,value in metadata['hashes'].items():
        assert digest(ROOT/name)==value
    assert metadata['passed'] and json.loads((setup.CONTROL/'replay.json').read_text())['passed']
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=9,initializer=setup.initialize) as pool:
        for i,row in enumerate(pool.map(evaluate,[(e,u) for e in OFFSETS for u in setup.ANGLES])):
            path = OUT/f'point-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    summaries = {label:{e:{key:max(abs(float(v)) for row in rows if row['offset']==e
                                  for v in row['pairs']['120'][label][key]) for key in ('full','boundary','remainder')}
                       for e in OFFSETS} for label in ('0','1','2','3')}
    paths = [Path(__file__),Path(setup.__file__),Path(prior.__file__),setup.CONTROL/'report.json',setup.CONTROL/'replay.json',prior.FIELD]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_fit_probes','sgb_factored_infinity','sgb_rotating_pilot','sgb_kerr_source','sgb_operator_precision_audit','sgb_rotating_decay_weights','sgb_spectral_precision_audit')]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),scaled_maxima=summaries,
                  max_unscaled_closure=max(float(v) for r in rows for v in r['closures'].values()),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='epsilon=(r-rH)/rH at exact Kerr root.All4states.Full/frozen-boundary/remainder actions scaled epsilon^2. Boundary profile radially constant retaining angular jets.Not analytic pole proof,global correction,invariant norm or physical qualification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Exact-root boundary attribution replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
