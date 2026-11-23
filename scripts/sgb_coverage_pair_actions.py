"""Diagnostic exact actions for both retained, unqualified coverage solves."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_radial_action_check as prior
from sgb_multiscale_design import OUT as DESIGN, ROOT
from sgb_multiscale_fit import OUT as FIT
from sgb_coverage_input_diagnostic import OUT as INPUT
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-coverage-pair-actions-v1'


def evaluate(task):
    label,row = task
    prior.SOLUTION,prior.PARAMETERS = FITS[label]
    return dict(fit=label,**prior.check(row))


def main():
    global FITS
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    manifests = [DESIGN/'report.json',DESIGN/'exact-check.json',FIT/'replay-audit.json',INPUT/'report.json']
    for path in manifests:
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value, name
    assert not json.loads((FIT/'replay.json').read_text())['passed']
    assert json.loads((DESIGN/'exact-check.json').read_text())['passed']
    assert digest(DESIGN/'design.npz')==json.loads((DESIGN/'report.json').read_text())['array_sha256']
    with np.load(DESIGN/'design.npz') as saved:
        prior.DATA = {key:saved[key] for key in saved.files}
    with np.load(INPUT/'inputs.npz') as saved:
        assert np.array_equal(saved['selected'],prior.DATA['selected'])
        prior.EXPANDED,prior.TARGET = saved['expanded'],saved['target']
    mapping = prior.prior.base.MAP/'transform.npz'
    prior.T_INT,prior.T_EXP = prior.prior.dyadic(np.load(mapping)['rounded'])
    p = 1+np.sqrt(1-.85**2)
    prior.SCALE = prior.prior.base.frame_scale(prior.DATA['points'][prior.DATA['selected']],4,p)
    reports = dict(original=json.loads((FIT/'report.json').read_text()),
                   replay=json.loads((FIT/'replay.json').read_text())['observed'])
    FITS = {}
    for label,filename in (('original','solve.npz'),('replay','replay-solve.npz')):
        with np.load(FIT/filename) as saved:
            assert np.array_equal(saved['columns'],prior.DATA['columns'])
            FITS[label] = saved['solution'],reports[label]['rows'][0]['parameters']
    tasks = [(label,row) for label in FITS for row in json.loads((DESIGN/'exact-check.json').read_text())['rows']]
    assert len(tasks)==128
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork')) as pool:
        for row in pool.map(evaluate,tasks):
            path = OUT/f'{row["fit"]}-{row["index"]}-{row["component"]}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    inputs = {(r['fit'],r['index']):r for r in json.loads((INPUT/'report.json').read_text())['rows']}
    with mp.workdps(100):
        closure = max(abs(mp.mpf(row['signed']['reference'])+mp.mpf(row['signed']['recovery_delta'])-
                          mp.mpf(inputs[row['fit'],row['index']]['pairs']['160']['stored'][row['component']])) for row in rows)
        linkage = mp.nstr(closure,40)
    maxima = {label:{key:max(abs(float(r['signed'][key])) for r in rows if r['fit']==label)
                     for key in ('reference','emitted','product_delta','final_delta','recovery_delta')} for label in FITS}
    paths = [Path(__file__),Path(prior.__file__),Path(prior.prior.__file__),mapping,DESIGN/'design.npz',
             INPUT/'inputs.npz',FIT/'report.json',FIT/'replay.json',FIT/'solve.npz',FIT/'replay-solve.npz']+manifests
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),maxima=maxima,
                  input_stage_linkage_max=linkage,input_stage_linkage_passed=bool(closure<mp.mpf('1e-40')),
                  gate=1e-9,hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='128diagnostic actions,64rows per retained fit,exact products,100/120arithmetic. Passing arithmetic checks does not qualify failed-replay fits. Linkage tolerance covers40digit residual serialization. No continuum convergence or independent physical review.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Retained-pair exact-action replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed'] and report['input_stage_linkage_passed']


if __name__=='__main__':
    main()
