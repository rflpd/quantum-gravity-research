"""Retained-pair input-stage attribution; no qualification of failed fits."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np
import sgb_input_stage_high_precision as high
from sgb_multiscale_design import OUT as DESIGN, ADDED, ROOT
from sgb_multiscale_fit import OUT as FIT
from sgb_split_radial_design import digest

prior = high.prior
OUT = ROOT/'data/derived/sgb-coverage-input-diagnostic-v1'
LOCAL = ROOT/'data/derived/sgb-multiscale-local-cache-v1/local-operators.npz'


def initialize():
    global PARAMETERS
    prior.initialize()
    with np.load(LOCAL) as new:
        prior.EXTRA = {key:np.concatenate((prior.EXTRA[key],new[key])) for key in ('points','operators','targets')}
    with np.load(ADDED/'added.npz') as new:
        prior.EXPANDED = {key:np.concatenate((prior.EXPANDED[key],new[key])) for key in ('points','expanded','targets')}
    prior.CAPTURE = OUT/'inputs.npz'
    PARAMETERS = dict(original=json.loads((FIT/'report.json').read_text())['rows'][0]['parameters'],
                      replay=json.loads((FIT/'replay.json').read_text())['observed']['rows'][0]['parameters'])


def evaluate(task):
    label,index = task
    prior.PARAMETERS = PARAMETERS[label]
    return dict(fit=label,**high.audit(index))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    manifests = [DESIGN/'report.json',FIT/'report.json',FIT/'replay-audit.json',
                 ROOT/'data/derived/sgb-multiscale-local-cache-v1/report.json']
    for path in manifests:
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value, name
    assert not json.loads((FIT/'replay.json').read_text())['passed']
    initialize()
    data = np.load(DESIGN/'design.npz')
    selected = data['selected']
    assert len(selected)==19
    expanded,targets = [],[]
    p = 1+np.sqrt(1-.85**2)
    for index in selected:
        if index<1728:
            x,u = prior.CACHE['points'][index]
            local = np.array([prior.CACHE['operators'][index,b,c] for b,c in prior.physics.COMPONENTS])
            expanded.append(local@prior.basis_jets(x,u,26,30,p))
            targets.append([prior.CACHE['targets'][index,b,c] for b,c in prior.physics.COMPONENTS])
        else:
            assert np.array_equal(data['points'][index],prior.EXTRA['points'][index-1728])
            expanded.append(prior.EXPANDED['expanded'][index-1728])
            targets.append(prior.EXPANDED['targets'][index-1728])
    arrays = dict(selected=selected,expanded=np.array(expanded),target=np.array(targets))
    if args.verify:
        with np.load(OUT/'inputs.npz') as saved:
            assert all(np.array_equal(value,saved[key]) for key,value in arrays.items())
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(OUT/'inputs.npz',**arrays)
    tasks = [(label,int(index)) for label in ('original','replay') for index in selected]
    rows = []
    with ProcessPoolExecutor(max_workers=32,initializer=initialize) as pool:
        for row in pool.map(evaluate,tasks):
            path = OUT/f'{row["fit"]}-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    maxima = {label:{key:max(abs(float(v)) for row in rows if row['fit']==label for v in row['pairs']['160'][key])
                     for key in rows[0]['pairs']['160']} for label in ('original','replay')}
    paths = [Path(__file__),Path(high.__file__),Path(prior.__file__),LOCAL,ADDED/'added.npz',
             prior.EXPANSIONS,prior.OLD/'operators.npz',prior.ADDED/'local-operators.npz',
             prior.physics.SCALAR,DESIGN/'design.npz',FIT/'replay.json',OUT/'inputs.npz']+manifests
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_fit_probes','sgb_factored_basis','sgb_factored_infinity','sgb_operator_precision_audit','sgb_source_precision_audit','sgb_spectral_precision_audit','sgb_rotating_pilot','sgb_kerr_source','sgb_rotating_decay_weights')]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),maxima=maxima,
                  failure_count=sum(len(r['failures']) for r in rows),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Both unqualified retained fields at19training coordinates.140/160precision,40digit stages,1e-65unscaled closure. Starts with expanded equations applied to serialized parameters, not normalized solver residual. Not refit sensitivity, acceptance or continuum convergence.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Coverage input diagnostic replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
