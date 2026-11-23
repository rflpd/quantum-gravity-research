"""Known-field errors and fresh linearized equation errors, all fits retained."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_factored_fit_probes as physics
from sgb_manufactured_fit import OUT as FIT, FIELD, ROOT
from sgb_split_radial_design import digest

PROJECTION = ROOT/'data/derived/sgb-manufactured-representation-v1/report.json'
OUT = ROOT/'data/derived/sgb-manufactured-fit-diagnostic-v1'


def initialize():
    global FN,MAP,TARGET,PARAMETERS
    FN,MAP = physics.metric_function(),physics.local_maps()[0]
    TARGET = json.loads(FIELD.read_text())['parameters']
    PARAMETERS = dict(projected=json.loads(PROJECTION.read_text())['parameters'],
                      original=json.loads((FIT/'report.json').read_text())['parameters'],
                      replay=json.loads((FIT/'replay.json').read_text())['observed']['parameters'])


def evaluate(point):
    xs,us = point
    pairs = {}
    for digits in (90,110):
        with mp.workdps(digits):
            x,u = mp.mpf(xs),mp.mpf(us)
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            r = p/x
            bg = list(map(mp.mpf,FN(a,r,u)))
            mapping = np.asarray(MAP(a,r,u),dtype=object)
            target = physics.jets(TARGET,26,30,x,u,p)
            scale = physics.frame_scale(np.array([[float(x),float(u)]]),4,float(p))[0]
            values = {}
            for label,parameters in PARAMETERS.items():
                delta = [v-w for v,w in zip(physics.jets(parameters,26,30,x,u,p),target)]
                h = [mp.fsum(mp.mpf(mapping[k,j])*delta[j] for j in range(24)) for k in range(112)]
                step = mp.power(10,-digits//2)
                result = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                error = [mp.im(result[b,c])/step*mp.mpf(float(w)) for (b,c),w in zip(physics.COMPONENTS,scale)]
                values[label] = dict(jet_error=[mp.nstr(v,40) for v in delta],equation_error=[mp.nstr(v,40) for v in error])
            pairs[str(digits)] = values
    return dict(x=xs,u=us,pairs=pairs,passed=pairs['90']==pairs['110'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    paths = [Path(__file__),Path(physics.__file__),FIELD,PROJECTION,FIT/'report.json',FIT/'replay.json']
    for path in (FIELD,PROJECTION,FIT/'report.json'):
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value
    points = [(r['x'],r['u']) for r in json.loads(FIELD.read_text())['rows']]
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=18,initializer=initialize) as pool:
        for i,row in enumerate(pool.map(evaluate,points)):
            path = OUT/f'point-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    maxima = {label:dict(equation=max(abs(float(v)) for r in rows for v in r['pairs']['110'][label]['equation_error']),
                         jets={name:max(abs(float(r['pairs']['110'][label]['jet_error'][6*f+j])) for r in rows for f in range(4))
                               for j,name in enumerate(('value','r','u','rr','ru','uu'))}) for label in ('projected','original','replay')}
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_infinity','sgb_rotating_pilot','sgb_kerr_source','sgb_operator_precision_audit','sgb_rotating_decay_weights','sgb_spectral_precision_audit')]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),maxima=maxima,
                  solve_replay_passed=json.loads((FIT/'replay.json').read_text())['passed'],
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='18inspected points; errors relative to exact target.Equation error is fresh L[fitted-target], valid by linearity, not physical sGB source.90/110agreement40digits. Projection and both solves retained.No fit promotion or continuum bound.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Manufactured fit diagnostic replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
