"""Fixed-field input error decomposition at prescribed captured points."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_factored_fit_probes as physics
from sgb_factored_basis import basis_jets

ROOT = physics.ROOT
OUT = ROOT/'data/derived/sgb-input-stage-audit-v1'
OLD = ROOT/'data/derived/sgb-angular-density-cache-v1'
ADDED = ROOT/'data/derived/sgb-added-local-cache-v1'
FIT = ROOT/'data/derived/sgb-split-design-fit-v2/report.json'
EXPANSIONS = ROOT/'data/derived/sgb-factored-fit-v1/added.npz'
CAPTURE = ROOT/'data/derived/sgb-refined-solve-capture-v1/intermediates.npz'


def initialize():
    global FN,MAPPING,PARAMETERS,SCALAR,ELLS,CACHE,EXTRA,EXPANDED
    FN = physics.metric_function()
    MAPPING = physics.local_maps()[0]
    PARAMETERS = json.loads(FIT.read_text())['rows'][0]['parameters']
    scalar = next(r for r in json.loads(physics.SCALAR.read_text())['results'] if r['a']==.85)
    ELLS = sorted(map(int,scalar['coefficients128']))
    SCALAR = np.array([scalar['coefficients128'][str(e)] for e in ELLS]).T
    CACHE,EXTRA,EXPANDED = np.load(OLD/'operators.npz'),np.load(ADDED/'local-operators.npz'),np.load(EXPANSIONS)


def audit(index):
    p0 = 1+np.sqrt(1-.85**2)
    if index<1728:
        x0,u0 = CACHE['points'][index]
        local = np.array([CACHE['operators'][index,b,c] for b,c in physics.COMPONENTS])
        target = np.array([CACHE['targets'][index,b,c] for b,c in physics.COMPONENTS])
        expanded = local@basis_jets(x0,u0,26,30,p0)
    else:
        j = index-1728
        x0,u0 = EXTRA['points'][j]
        local,target = EXTRA['operators'][j],EXTRA['targets'][j]
        expanded = EXPANDED['expanded'][j]
    scale = physics.frame_scale(np.array([[x0,u0]]),4,p0)[0]
    previous = None
    for digits in (90,110):
        with mp.workdps(digits):
            f = lambda v:mp.mpf(str(v)) if isinstance(v,(str,np.str_)) else mp.mpf(float(v))
            a,p,x,u,r = map(f,(.85,p0,x0,u0,p0/x0))
            params = list(map(mp.mpf,PARAMETERS))
            native = physics.jets(PARAMETERS,26,30,x,u,p)
            consistent = physics.jets(PARAMETERS,26,30,p/r,u,p)
            bg = list(map(mp.mpf,FN(a,r,u)))
            matrix = np.asarray(MAPPING(a,r,u),dtype=object)
            source,_,_ = physics.source_at(FN,a,r,u,physics.spectral_jets(SCALAR,ELLS,p/r,u,p))
            def action(values):
                h = [mp.fsum(mp.mpf(matrix[k,t])*values[t] for t in range(24)) for k in range(112)]
                step = mp.power(10,-digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                return [mp.im(ricci[b,c])/step for b,c in physics.COMPONENTS]
            fresh = action(native)
            corrected = action(consistent)
            stages = {key:[] for key in ('stored','basis_expansion_delta','operator_delta','source_delta','coordinate_delta','fresh_consistent')}
            for k,(b,c) in enumerate(physics.COMPONENTS):
                w = f(scale[k])
                original = mp.fsum(f(v)*q for v,q in zip(expanded[k],params))-f(target[k])
                local_value = mp.fsum(f(v)*q for v,q in zip(local[k],native))
                values = [original,local_value-f(target[k])-original,fresh[k]-local_value,
                          f(target[k])-source[b,c],corrected[k]-fresh[k],corrected[k]-source[b,c]]
                assert abs(sum(values[:5])-values[5])<mp.mpf('1e-65')
                for key,value in zip(stages,values):
                    stages[key].append(mp.nstr(value*w,40))
            if previous is not None:
                assert stages==previous
            previous = stages
    return dict(index=index,x=float(x0),u=float(u0),stages=stages)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    manifests = [OLD/'report.json',ADDED/'report.json',FIT,EXPANSIONS.parent/'report.json']
    for path in manifests:
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value
    indices = np.load(CAPTURE)['selected'].tolist()
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=13,initializer=initialize) as pool:
        rows = list(pool.map(audit,indices))
    paths = [Path(__file__),Path(physics.__file__),OLD/'operators.npz',ADDED/'local-operators.npz',EXPANSIONS,CAPTURE,physics.SCALAR]+manifests
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_operator_precision_audit','sgb_source_precision_audit','sgb_spectral_precision_audit','sgb_rotating_pilot','sgb_kerr_source','sgb_rotating_decay_weights')]
    maxima = {key:max(abs(float(v)) for row in rows for v in row['stages'][key]) for key in rows[0]['stages']}
    report = dict(rows=rows,maxima=maxima,precision_agreement=True,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Fixed unrefined degree26 parameters at13 captured training points. Stored expansion to native basis, cached operator, cached source, coordinate consistency deltas. Signed telescoping identity and90/110 agreement. Not a refit or global error bound.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Input-stage audit replay passed',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(maxima,indent=2),flush=True)


if __name__=='__main__':
    main()
