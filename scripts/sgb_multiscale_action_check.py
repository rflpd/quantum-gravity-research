"""Fitted-vector action gates on old rows and six new coverage extremes."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import numpy as np
import sgb_radial_action_check as prior
from sgb_multiscale_design import OUT as DESIGN, ADDED, ROOT
from sgb_multiscale_fit import OUT as FIT
from sgb_split_radial_design import digest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    for path in (DESIGN/'report.json',DESIGN/'exact-check.json',FIT/'report.json'):
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value, name
    assert json.loads((DESIGN/'exact-check.json').read_text())['passed']
    assert json.loads((FIT/'replay.json').read_text())['passed']
    assert digest(DESIGN/'design.npz')==json.loads((DESIGN/'report.json').read_text())['array_sha256']
    with np.load(DESIGN/'design.npz') as saved:
        prior.DATA = {k:saved[k] for k in saved.files}
    prior.SOLUTION = np.load(FIT/'solve.npz')['solution']
    prior.PARAMETERS = json.loads((FIT/'report.json').read_text())['rows'][0]['parameters']
    base = prior.prior.base
    mapping = base.MAP/'transform.npz'
    prior.T_INT,prior.T_EXP = prior.prior.dyadic(np.load(mapping)['rounded'])
    old = np.load(base.OLD/'operators.npz')
    extra = np.load(base.EXTRA/'added.npz')
    new = np.load(ADDED/'added.npz')
    p = 1+np.sqrt(1-.85**2)
    expanded,targets = [],[]
    for index in prior.DATA['selected']:
        if index<1728:
            local = np.array([old['operators'][index,b,c] for b,c in base.COMPONENTS])
            x,u = old['points'][index]
            expanded.append(local@base.basis_jets(x,u,26,30,p))
            targets.append([old['targets'][index,b,c] for b,c in base.COMPONENTS])
        else:
            source,offset = (extra,1728) if index<1989 else (new,1989)
            expanded.append(source['expanded'][index-offset])
            targets.append(source['targets'][index-offset])
    prior.EXPANDED,prior.TARGET = np.array(expanded),np.array(targets)
    prior.SCALE = base.frame_scale(prior.DATA['points'][prior.DATA['selected']],4,p)
    tasks = json.loads((DESIGN/'exact-check.json').read_text())['rows']
    assert len(tasks)==64
    with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(prior.check,tasks))
    paths = [Path(__file__),Path(prior.__file__),Path(prior.prior.__file__),
             DESIGN/'report.json',DESIGN/'exact-check.json',DESIGN/'design.npz',mapping,
             base.OLD/'operators.npz',base.EXTRA/'added.npz',ADDED/'added.npz',
             FIT/'report.json',FIT/'replay.json',FIT/'solve.npz']
    report = dict(n=26,lmax=30,rows=rows,passed=all(r['passed'] for r in rows),gate=1e-9,
                  maxima={key:max(abs(float(r['signed'][key])) for r in rows) for key in ('product_delta','final_delta','recovery_delta')},
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='64selected fitted-vector actions with exact products and100/120evaluation. Fixed physical scaling. Not fresh continuum residuals, full-matrix bounds or convergence.')
    path = FIT/'action-check.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Coverage fitted-action replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
