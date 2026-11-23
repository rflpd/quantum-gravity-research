"""Full exact manufactured sources with retained production precision checks."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np
import sgb_manufactured_source_pilot as prior
from sgb_multiscale_design import OUT as DESIGN
from sgb_split_radial_design import digest

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-manufactured-source-cache-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    pilot = json.loads((prior.OUT/'report.json').read_text())
    design = json.loads((DESIGN/'report.json').read_text())
    assert pilot['passed']
    for report in (pilot,design):
        for name,value in report['hashes'].items():
            assert digest(ROOT/name)==value, name
    assert digest(DESIGN/'design.npz')==design['array_sha256']
    points = np.load(DESIGN/'design.npz')['points']
    assert points.shape==(2313,2)
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32,initializer=prior.initialize) as pool:
        for row in pool.map(prior.evaluate,list(enumerate(points))):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
            if len(rows)%128==0:
                print(f'Manufactured source {len(rows)}/2313',flush=True)
    pilot_match = True
    for old in pilot['rows']:
        new = dict(rows[1989+old['index']])
        new['index'] = old['index']
        pilot_match = pilot_match and new==old
    passed = all(r['passed'] for r in rows) and pilot_match
    arrays = dict(points=points,targets=np.array([r['pairs']['120']['exact'] for r in rows]),
                  exact_targets=np.array([r['exact_source'] for r in rows]))
    path = OUT/'sources.npz'
    if passed:
        if args.verify:
            with np.load(path) as saved:
                assert set(saved.files)==set(arrays)
                assert all(np.array_equal(saved[key],value) for key,value in arrays.items())
        else:
            np.savez_compressed(path,**arrays)
    paths = [Path(__file__),Path(prior.__file__),prior.OUT/'report.json',DESIGN/'report.json',DESIGN/'design.npz']
    paths += [ROOT/name for name in pilot['hashes']]
    report = dict(passed=passed,points=len(rows),pilot_exact=pilot_match,
                  failed_indices=[r['index'] for r in rows if not r['passed']],
                  max_relative_jet_error=max(float(v['relative_jet_error']) for r in rows for v in r['pairs'].values()),
                  max_relative_source_error=max(float(v['relative_source_error']) for r in rows for v in r['pairs'].values()),
                  array_sha256=digest(path) if passed else None,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  point_hashes={f'point-{r["index"]}.json':digest(OUT/f'point-{r["index"]}.json') for r in rows},
                  scope='2313 exact rational direct-metric sources with100/120production comparisons.60digit agreement and1e-70relative gates. Full reconstruction on verify, not merely hashes. Artificial target unchanged; no source fit, acceptance or physical discovery.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Full manufactured-source reconstruction matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','point_hashes')},indent=2),flush=True)
    assert passed


if __name__=='__main__':
    main()
