"""Pointwise rational certificates for affected columns on the frozen grid."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s
import sgb_pilot_exact_zeros_v2 as setup

prior = setup.prior
ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-coverage-exact-columns-v1'
GRID = ROOT/'data/derived/sgb-multiscale-coverage-pilot-v1/points.npz'
CONTROLS = ROOT/'data/derived/sgb-exact-tangent-controls-v1/report.json'


def check(task):
    index,point = task
    x,u = point
    p = 1+np.sqrt(1-.85**2)
    values = [s.Rational(float(v)) for v in (.85,p/x,u)]
    bg = [v.subs(dict(zip(prior.SYMBOLS,values))) for v in prior.EXPRESSIONS]
    mapping = np.asarray(prior.MAPPING(*values),dtype=object)
    assert all(s.sympify(v).is_Rational for v in bg+list(mapping.flat))
    entries = []
    for j in (12,13,14):
        result = prior.linear_ricci(bg,[s.Rational(v) for v in mapping[:,j]])
        for i,(b,c) in enumerate(prior.COMPONENTS):
            value = result[b][c]
            entries.append(dict(component=i,column=j,numerator=str(value.numerator),denominator=str(value.denominator)))
    return dict(index=index,point=list(point),coordinates_rational=[str(v) for v in values],entries=entries,
                zero_count=sum(r['numerator']=='0' for r in entries))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    pilot = json.loads(prior.SOURCE.read_text())
    controls = json.loads(CONTROLS.read_text())
    for metadata in (pilot,controls):
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value
    assert controls['passed']
    points = np.load(GRID)['points']
    assert len(points)==324
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32,initializer=setup.initialize) as pool:
        for row in pool.map(check,list(enumerate(points))):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
            if len(rows)%32==0:
                print(f'Exact columns {len(rows)}/{len(points)}',flush=True)
    for control in controls['rows']:
        lookup = {(r['component'],r['column']):r for r in rows[control['index']]['entries']}
        for c in control['controls']:
            entry = lookup[c['component'],c['column']]
            from fractions import Fraction
            assert str(Fraction(int(entry['numerator']),int(entry['denominator'])))==c['exact_rational']
    for row in pilot['rows']:
        lookup = {(r['component'],r['column']):r for r in rows[row['index']]['entries']}
        for i in range(8):
            for j in range(24):
                if row['pairs']['100']['operator'][i][j]!=row['pairs']['120']['operator'][i][j]:
                    assert lookup[i,j]['numerator']=='0'
    paths = [Path(__file__),Path(setup.__file__),Path(prior.__file__),GRID,CONTROLS,prior.SOURCE,
             ROOT/'scripts/sgb_exact_tangent_ricci.py',ROOT/'scripts/sgb_rotating_pilot.py',ROOT/'scripts/sgb_rotating_fit_diagnostics.py']
    report = dict(points=len(rows),columns=[12,13,14],entries=sum(len(r['entries']) for r in rows),
                  zeros=sum(r['zero_count'] for r in rows),zero_counts=sorted(set(r['zero_count'] for r in rows)),
                  pilot_zeros_and_nonzero_controls_exact=True,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  point_hashes={f'point-{r["index"]}.json':digest(OUT/f'point-{r["index"]}.json') for r in rows},
                  scope='Exact rational certificates for24selected entries at each of324frozen coordinates. No universal symbolic mask, no certification of remaining operator columns or fresh physical fit.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Full exact-column reconstruction passed',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','point_hashes')},indent=2),flush=True)


if __name__=='__main__':
    main()
