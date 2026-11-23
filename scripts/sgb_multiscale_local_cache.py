"""Retain dual-precision operators with coordinate-specific exact-zero checks."""
import argparse
import copy
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_multiscale_coverage_pilot as pilot

ROOT = pilot.ROOT
OUT = ROOT/'data/derived/sgb-multiscale-local-cache-v1'
CERT = ROOT/'data/derived/sgb-coverage-exact-columns-v1'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evaluate(task):
    index, point = task
    certificate = json.loads((CERT/f'point-{index}.json').read_text())
    p = 1+np.sqrt(1-.85**2)
    coordinates = [str(Fraction(float(v))) for v in (.85,p/point[0],point[1])]
    assert certificate['index']==index and certificate['point']==list(point)
    assert certificate['coordinates_rational']==coordinates
    raw = pilot.evaluate(task)
    corrected = copy.deepcopy(raw['pairs'])
    controls = []
    assert len(certificate['entries'])==24
    assert {(e['component'],e['column']) for e in certificate['entries']}=={(i,j) for i in range(8) for j in (12,13,14)}
    for entry in certificate['entries']:
        i,j = entry['component'],entry['column']
        if entry['numerator']=='0':
            for pair in corrected.values():
                pair['operator'][i][j]='0.0'
        else:
            with mp.workdps(120):
                exact = mp.nstr(mp.mpf(entry['numerator'])/mp.mpf(entry['denominator']),75)
            controls.append(dict(component=i,column=j,exact=exact,
                                 passed=all(pair['operator'][i][j]==exact for pair in raw['pairs'].values())))
    return dict(index=index,point=list(point),raw=raw,corrected=corrected,controls=controls,
                passed=corrected['100']==corrected['120'] and all(c['passed'] for c in controls))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((CERT/'report.json').read_text())
    pilot_metadata = json.loads((pilot.OUT/'report.json').read_text())
    for report in (metadata,pilot_metadata):
        for name,value in report['hashes'].items():
            assert digest(ROOT/name)==value, name
    for name,value in metadata['point_hashes'].items():
        assert digest(CERT/name)==value, name
    points = np.load(pilot.OUT/'points.npz')['points']
    assert points.shape==(324,2)
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32,initializer=pilot.prior.assembly.init_worker) as pool:
        for row in pool.map(evaluate,list(enumerate(points))):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
            if len(rows)%32==0:
                print(f'Local operators {len(rows)}/324',flush=True)
    arrays = dict(points=points,
                  operators=np.array([r['corrected']['100']['operator'] for r in rows]),
                  targets=np.array([r['corrected']['100']['target'] for r in rows]))
    paths = [Path(__file__),Path(pilot.__file__),CERT/'report.json',pilot.OUT/'report.json']
    paths += [ROOT/name for name in pilot_metadata['hashes']]
    report = dict(passed=all(r['passed'] for r in rows),points=len(rows),
                  raw_agreements=sum(r['raw']['passed'] for r in rows),
                  corrected_agreements=sum(r['corrected']['100']==r['corrected']['120'] for r in rows),
                  nonzero_controls=sum(len(r['controls']) for r in rows),
                  nonzero_control_failures=sum(not c['passed'] for r in rows for c in r['controls']),
                  failed_indices=[r['index'] for r in rows if not r['passed']],
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  point_hashes={f'point-{r["index"]}.json':digest(OUT/f'point-{r["index"]}.json') for r in rows},
                  scope='324 rounded-coordinate local operators and sources; 75-digit agreement at 100/120 precision after pointwise certified zeros only. Raw results retained. Not a fit or physical validation.')
    if args.verify:
        assert json.loads((OUT/'report.json').read_text())==report
        if report['passed']:
            with np.load(OUT/'local-operators.npz') as saved:
                assert set(saved.files)==set(arrays)
                for key,value in arrays.items():
                    assert np.array_equal(saved[key],value), key
        print('Full local-cache replay matches',flush=True)
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
        if report['passed']:
            np.savez_compressed(OUT/'local-operators.npz',**arrays)
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','point_hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
