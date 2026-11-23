"""Exact-target discrete defects before fitting, with separate projection checks."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_extended_design as base
from sgb_manufactured_fit import OUT as FIT, FIELD, SOURCE, DESIGN, ROOT
from sgb_multiscale_design import ADDED
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-manufactured-discrete-defect-v1'
PROJECTION = ROOT/'data/derived/sgb-manufactured-representation-v1/report.json'


def evaluate(index):
    exact_actions = [sum((Fraction(float(EXPANDED[index,k,j]))*v for j,v in NONZERO),Fraction()) for k in range(8)]
    defects = {key:[] for key in ('stored','target_rounding','direct_defect')}
    for k,action in enumerate(exact_actions):
        rounded = Fraction(float(TARGETS[index,k]))
        source = Fraction(EXACT_SOURCE[index,k])
        scale = Fraction(float(SCALE[index,k]))
        for key,value in zip(defects,(action-rounded,rounded-source,action-source)):
            defects[key].append(value*scale)
        assert defects['stored'][-1]+defects['target_rounding'][-1]==defects['direct_defect'][-1]
    pairs = {}
    for digits in (100,120):
        with mp.workdps(digits):
            convert = lambda v:mp.mpf(v.numerator)/v.denominator
            stages = {key:[mp.nstr(convert(v),40) for v in values] for key,values in defects.items()}
            stages['normalized_stored'] = [mp.nstr(convert(v)/mp.mpf(float(NORMS[k])),40) for k,v in enumerate(defects['stored'])]
            if index in SELECTED:
                projected = [(mp.fsum(mp.mpf(float(o))*mp.mpf(p) for o,p in zip(EXPANDED[index,k],PARAMETERS))-
                              mp.mpf(float(TARGETS[index,k])))*mp.mpf(float(SCALE[index,k])) for k in range(8)]
                stages['projected_stored'] = [mp.nstr(v,40) for v in projected]
                stages['projection_delta'] = [mp.nstr(v-convert(w),40) for v,w in zip(projected,defects['stored'])]
            pairs[str(digits)] = stages
    return dict(index=index,point=list(POINTS[index]),pairs=pairs,passed=pairs['100']==pairs['120'])


def main():
    global EXPANDED,NONZERO,TARGETS,EXACT_SOURCE,SCALE,NORMS,SELECTED,PARAMETERS,POINTS
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    manifests = [DESIGN/'report.json',SOURCE/'report.json',FIT/'report.json',FIELD,PROJECTION]
    for path in manifests:
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value, name
    assert digest(DESIGN/'design.npz')==json.loads(manifests[0].read_text())['array_sha256']
    assert digest(SOURCE/'sources.npz')==json.loads(manifests[1].read_text())['array_sha256']
    old,extra,new = np.load(base.OLD/'operators.npz'),np.load(base.EXTRA/'added.npz'),np.load(ADDED/'added.npz')
    p = 1+np.sqrt(1-.85**2)
    expanded = [np.array([m[b,c] for b,c in base.COMPONENTS])@base.basis_jets(x,u,26,30,p)
                for m,(x,u) in zip(old['operators'][:1728],old['points'][:1728])]
    EXPANDED = np.concatenate((expanded,extra['expanded'],new['expanded']))
    data = np.load(DESIGN/'design.npz')
    POINTS = data['points']
    assert np.array_equal(POINTS,np.concatenate((old['points'][:1728],extra['points'],new['points'])))
    SELECTED = set(map(int,data['selected']))
    captured = ROOT/'data/derived/sgb-coverage-input-diagnostic-v1/inputs.npz'
    with np.load(captured) as saved:
        assert np.array_equal(EXPANDED[saved['selected']],saved['expanded'])
    TARGETS = np.load(FIT/'rhs.npz')['targets']
    EXACT_SOURCE = np.load(SOURCE/'sources.npz')['exact_targets']
    SCALE,NORMS = base.frame_scale(POINTS,4,p),data['norms']
    NONZERO = [(i,Fraction(v)) for i,v in enumerate(json.loads(FIELD.read_text())['parameters']) if Fraction(v)]
    PARAMETERS = json.loads(PROJECTION.read_text())['parameters']
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork')) as pool:
        for row in pool.map(evaluate,range(len(POINTS))):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    keys = ('stored','target_rounding','direct_defect','normalized_stored','projected_stored','projection_delta')
    maxima = {key:max((abs(float(v)),r['index'],k) for r in rows if key in r['pairs']['120']
                       for k,v in enumerate(r['pairs']['120'][key])) for key in keys}
    paths = [Path(__file__),base.OLD/'operators.npz',base.EXTRA/'added.npz',ADDED/'added.npz',
             DESIGN/'design.npz',SOURCE/'sources.npz',FIT/'rhs.npz',captured]+manifests
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_rotating_decay_weights','sgb_spectral_precision_audit')]
    report = dict(passed=all(r['passed'] for r in rows),points=len(rows),projection_points=len(SELECTED),
                  maxima={key:dict(value=v,index=i,component=k) for key,(v,i,k) in maxima.items()},
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  point_hashes={f'point-{r["index"]}.json':digest(OUT/f'point-{r["index"]}.json') for r in rows},
                  scope='Exact rational expanded-row action on exact target at2313points. Source rounding separate; exact closure.19projection checks at100/120.40digit agreement. Not accepted fit, continuum error bound or physical result.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Manufactured discrete-defect replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','point_hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
