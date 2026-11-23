"""Diagnostic only: retained solve pair versus baseline at inspected points."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_angular_validation as prior
from sgb_multiscale_fit import OUT as FIT
from sgb_split_radial_design import digest

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-coverage-pair-diagnostic-v1'


def initialize():
    global PARAMETERS
    prior.initialize()
    PARAMETERS = dict(baseline=prior.PARAMETERS[30],
                      original=json.loads((FIT/'report.json').read_text())['rows'][0]['parameters'],
                      replay=json.loads((FIT/'replay.json').read_text())['observed']['rows'][0]['parameters'])


def evaluate(point):
    xs,us = point
    physics = prior.physics
    pairs = {}
    for digits in (90,110):
        with mp.workdps(digits):
            x,u = mp.mpf(xs),mp.mpf(us)
            a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
            r = p/x
            bg = list(map(mp.mpf,prior.FN(a,r,u)))
            mapping = np.asarray(prior.MAPPING(a,r,u),dtype=object)
            source,_,_ = physics.source_at(prior.FN,a,r,u,physics.spectral_jets(prior.SCALAR,prior.ELLS,x,u,p))
            scale = physics.frame_scale(np.array([[float(x),float(u)]]),4,float(p))[0]
            fits = {}
            for label,parameters in PARAMETERS.items():
                values = physics.jets(parameters,26,30,x,u,p)
                h = [mp.fsum(mp.mpf(mapping[k,t])*values[t] for t in range(24)) for k in range(112)]
                step = mp.power(10,-digits//2)
                ricci = physics.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                residual = [(mp.im(ricci[b,c])/step-source[b,c])*mp.mpf(float(w)) for (b,c),w in zip(physics.COMPONENTS,scale)]
                fits[label] = dict(jets=[mp.nstr(v,40) for v in values],residual=[mp.nstr(v,40) for v in residual])
            pairs[str(digits)] = fits
    return dict(x=xs,u=us,pairs=pairs,precision_equal=pairs['90']==pairs['110'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    reference = json.loads((prior.OUT/'report.json').read_text())
    for metadata in (reference,json.loads((FIT/'report.json').read_text()),json.loads((FIT/'replay-audit.json').read_text())):
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value, name
    assert not json.loads((FIT/'replay.json').read_text())['passed']
    protocol = json.loads(prior.PROTOCOL.read_text())
    points = [(x,u) for x in protocol['validation_x_decimal'] for u in protocol['validation_u_decimal']]
    assert len(points)==18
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
    baseline_match = all(row['pairs'][d]['baseline']==old['pairs'][d]['30']
                         for row,old in zip(rows,reference['rows']) for d in ('90','110'))
    with mp.workdps(70):
        maxima = {label:mp.nstr(max(abs(mp.mpf(v)) for row in rows for v in row['pairs']['110'][label]['residual']),30)
                  for label in ('baseline','original','replay')}
        differences = {key:mp.nstr(max(abs(mp.mpf(a)-mp.mpf(b)) for row in rows
                         for a,b in zip(row['pairs']['110']['original'][key],row['pairs']['110']['replay'][key])),30)
                       for key in ('jets','residual')}
        worse = {label:sum(max(abs(mp.mpf(v)) for v in row['pairs']['110'][label]['residual'])>
                           max(abs(mp.mpf(v)) for v in row['pairs']['110']['baseline']['residual']) for row in rows)
                 for label in ('original','replay')}
    paths = [Path(__file__),Path(prior.__file__),prior.OUT/'report.json',prior.PROTOCOL,
             FIT/'report.json',FIT/'replay.json',FIT/'replay-audit.json']
    report = dict(rows=rows,precision_equal=all(r['precision_equal'] for r in rows),baseline_exact=baseline_match,
                  residual_maxima=maxima,retained_pair_max_differences=differences,worse_than_baseline_points=worse,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Diagnostic of both unqualified retained coverage fits at18previously inspected points. No best-run selection, no acceptance-gate relaxation, no invariant bounds or continuum convergence.24reserved points untouched.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Retained-pair physical diagnostic replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['precision_equal'] and baseline_match


if __name__=='__main__':
    main()
