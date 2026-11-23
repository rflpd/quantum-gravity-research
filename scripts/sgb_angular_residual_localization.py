"""Fixed-field residual-change attribution and training-domain localization."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_factored_fit_probes as physics

ROOT = physics.ROOT
SOURCE = ROOT/'data/derived/sgb-angular-validation-v1/report.json'
DESIGN = ROOT/'data/derived/sgb-split-design-v1/design.npz'
OUT = ROOT/'data/derived/sgb-angular-residual-localization-v1'
LABELS = ('value','r','u','rr','ru','uu')


def initialize():
    global FN,MAPPING
    FN = physics.metric_function()
    MAPPING = physics.local_maps()[0]


def evaluate(row):
    pairs = {}
    for digits in (90,110):
        with mp.workdps(digits):
            x,u = mp.mpf(row['x']),mp.mpf(row['u'])
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            r = p/x
            bg = list(map(mp.mpf,FN(a,r,u)))
            matrix = np.asarray(MAPPING(a,r,u),dtype=object)
            scale = physics.frame_scale(np.array([[float(x),float(u)]]),4,float(p))[0]
            old,new = row['pairs']['110']['30'],row['pairs']['110']['34']
            delta = [mp.mpf(v)-mp.mpf(w) for v,w in zip(new['jets'],old['jets'])]
            contributions = []
            for j in range(6):
                h = [mp.fsum(mp.mpf(matrix[k,t])*delta[t] for t in range(j,24,6)) for k in range(112)]
                step = mp.power(10,-digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                contributions.append([mp.im(ricci[b,c])/step*mp.mpf(float(w)) for (b,c),w in zip(physics.COMPONENTS,scale)])
            actual = [mp.mpf(v)-mp.mpf(w) for v,w in zip(new['residual'],old['residual'])]
            errors = [abs(mp.fsum(c[k] for c in contributions)-actual[k]) for k in range(8)]
            pairs[str(digits)] = {label:[mp.nstr(v,40) for v in vector] for label,vector in zip(LABELS,contributions)}
            error = max(errors)
    return dict(x=row['x'],u=row['u'],contributions=pairs,
                precision_equal=pairs['90']==pairs['110'],closure_error=mp.nstr(error,40),
                closure_passed=bool(error<mp.mpf('1e-20')))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    source = json.loads(SOURCE.read_text())
    for name,value in source['hashes'].items():
        assert digest(ROOT/name)==value
    train = np.load(DESIGN)['points']
    lower,upper = float(train[:,0].min()),float(train[:,0].max())
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=18,initializer=initialize) as pool:
        rows = list(pool.map(evaluate,source['rows']))
    for row,reference in zip(rows,source['rows']):
        x = float(row['x'])
        row['radial_location'] = 'below_training' if x<lower else 'above_training' if x>upper else 'within_training'
        row['maxima'] = {L:max(abs(float(v)) for v in reference['pairs']['110'][L]['residual']) for L in ('26','30','34')}
        k = int(np.argmax([abs(float(v)) for v in reference['pairs']['110']['34']['residual']]))
        row['dominant_L34_component'] = list(physics.COMPONENTS[k])
        row['dominant_component_contributions'] = {label:row['contributions']['110'][label][k] for label in LABELS}
    regions = {region:{L:max(r['maxima'][L] for r in rows if r['radial_location']==region) for L in ('26','30','34')}
               for region in ('below_training','within_training','above_training')}
    paths = [Path(__file__),SOURCE,DESIGN,Path(physics.__file__)]+[ROOT/p for p in source['hashes']]
    report = dict(rows=rows,training_x_bounds=[lower,upper],regions=regions,
                  passed=all(r['precision_equal'] and r['closure_passed'] for r in rows),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Linear action of saved40digit jet differences, six derivative groups, source cancels. Closure1e-20 permits saved-jet rounding. Coordinate-dependent attribution, not independent physical effects or proof of causation. Radial bounding range only, not full multidimensional coverage.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Residual localization replay passed',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],regions=regions,max_closure=max(float(r['closure_error']) for r in rows)),indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
