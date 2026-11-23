"""Retained precision pairs with fitted-target bookkeeping and explicit failures."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_input_stage_audit as prior

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-input-stage-capture-v2'
physics = prior.physics


def audit(index):
    p0 = 1+np.sqrt(1-.85**2)
    if index<1728:
        x0,u0 = prior.CACHE['points'][index]
        local = np.array([prior.CACHE['operators'][index,b,c] for b,c in physics.COMPONENTS])
        target = np.array([prior.CACHE['targets'][index,b,c] for b,c in physics.COMPONENTS])
        cached_target = target
        expanded = local@prior.basis_jets(x0,u0,26,30,p0)
    else:
        j = index-1728
        x0,u0 = prior.EXTRA['points'][j]
        local,cached_target = prior.EXTRA['operators'][j],prior.EXTRA['targets'][j]
        target = prior.EXPANDED['targets'][j]
        expanded = prior.EXPANDED['expanded'][j]
    with np.load(prior.CAPTURE) as capture:
        i = list(capture['selected']).index(index)
        assert np.array_equal(expanded,capture['expanded'][i])
        assert np.array_equal(target,capture['target'][i])
    scale = physics.frame_scale(np.array([[x0,u0]]),4,p0)[0]
    pairs = {}
    closures = {}
    for digits in (90,110):
        with mp.workdps(digits):
            f = lambda v:mp.mpf(str(v)) if isinstance(v,(str,np.str_)) else mp.mpf(float(v))
            a,p,x,u,r = map(f,(.85,p0,x0,u0,p0/x0))
            params = list(map(mp.mpf,prior.PARAMETERS))
            native = physics.jets(prior.PARAMETERS,26,30,x,u,p)
            consistent = physics.jets(prior.PARAMETERS,26,30,p/r,u,p)
            bg = list(map(mp.mpf,prior.FN(a,r,u)))
            matrix = np.asarray(prior.MAPPING(a,r,u),dtype=object)
            source,_,_ = physics.source_at(prior.FN,a,r,u,physics.spectral_jets(prior.SCALAR,prior.ELLS,p/r,u,p))
            def action(values):
                h = [mp.fsum(mp.mpf(matrix[k,t])*values[t] for t in range(24)) for k in range(112)]
                step = mp.power(10,-digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                return [mp.im(ricci[b,c])/step for b,c in physics.COMPONENTS]
            fresh,corrected = action(native),action(consistent)
            stages = {key:[] for key in ('stored','basis_expansion_delta','operator_delta','target_rounding_delta','source_delta','coordinate_delta','fresh_consistent')}
            errors = []
            for k,(b,c) in enumerate(physics.COMPONENTS):
                original = mp.fsum(f(v)*q for v,q in zip(expanded[k],params))-f(target[k])
                local_value = mp.fsum(f(v)*q for v,q in zip(local[k],native))
                values = [original,local_value-f(target[k])-original,fresh[k]-local_value,
                          f(target[k])-f(cached_target[k]),f(cached_target[k])-source[b,c],
                          corrected[k]-fresh[k],corrected[k]-source[b,c]]
                errors.append(abs(sum(values[:-1])-values[-1]))
                for key,value in zip(stages,values):
                    stages[key].append(mp.nstr(value*f(scale[k]),40))
            pairs[str(digits)] = stages
            closures[str(digits)] = mp.nstr(max(errors),40)
    failures = []
    with mp.workdps(100):
        for key in stages:
            for k,(a,b) in enumerate(zip(pairs['90'][key],pairs['110'][key])):
                if a!=b:
                    failures.append(dict(stage=key,component=k,value90=a,value110=b,
                                         absolute_gap=mp.nstr(abs(mp.mpf(a)-mp.mpf(b)),40)))
    return dict(index=index,x=float(x0),u=float(u0),pairs=pairs,closures=closures,
                failures=failures,passed=not failures and all(float(v)<1e-65 for v in closures.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    manifests = [prior.OLD/'report.json',prior.ADDED/'report.json',prior.FIT,prior.EXPANSIONS.parent/'report.json']
    for path in manifests:
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value
    indices = np.load(prior.CAPTURE)['selected'].tolist()
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=13,initializer=prior.initialize) as pool:
        for row in pool.map(audit,indices):
            if not args.verify:
                with (OUT/f'point-{row["index"]}.json').open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            else:
                assert json.loads((OUT/f'point-{row["index"]}.json').read_text())==row
            rows.append(row)
    paths = [Path(__file__),Path(prior.__file__),Path(physics.__file__),prior.CAPTURE,prior.EXPANSIONS,
             prior.OLD/'operators.npz',prior.ADDED/'local-operators.npz',physics.SCALAR]+manifests
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_operator_precision_audit','sgb_source_precision_audit','sgb_spectral_precision_audit','sgb_rotating_pilot','sgb_kerr_source','sgb_rotating_decay_weights')]
    report = dict(passed=all(r['passed'] for r in rows),failure_count=sum(len(r['failures']) for r in rows),
                  rows=rows,hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Retained90/110 stages, starting expansions/targets exact to capture. Target rounding separate. Failed precision pairs retained, not qualified error attribution.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Captured input audit replay matches, including failures',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],failure_count=report['failure_count'],
                         failures=[dict(index=r['index'],failures=r['failures']) for r in rows if r['failures']]),indent=2),flush=True)
    if not report['passed']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
