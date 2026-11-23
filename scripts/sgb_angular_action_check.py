"""Actual angular-fit vectors checked with the established scaled-action gates."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path

import numpy as np
import sgb_radial_action_check as prior

ROOT = prior.ROOT


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lmax',type=int,choices=(26,34),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    design = ROOT/f'data/derived/sgb-angular-design-v1/angular-{args.lmax}'
    mapping = ROOT/f'data/derived/sgb-angular-map-v1/angular-{args.lmax}/transform.npz'
    added_path = ROOT/f'data/derived/sgb-angular-expansion-v1/angular-{args.lmax}/added.npz'
    fit = ROOT/f'data/derived/sgb-angular-fit-v1/angular-{args.lmax}'
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for path in (design/'report.json',design/'exact-check.json',fit/'report.json'):
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value
    assert json.loads((design/'exact-check.json').read_text())['passed']
    assert json.loads((fit/'replay.json').read_text())['passed']
    assert digest(design/'design.npz')==json.loads((design/'report.json').read_text())['array_sha256']
    with np.load(design/'design.npz') as saved:
        prior.DATA = {k:saved[k] for k in saved.files}
    prior.SOLUTION = np.load(fit/'solve.npz')['solution']
    prior.PARAMETERS = json.loads((fit/'report.json').read_text())['rows'][0]['parameters']
    prior.T_INT,prior.T_EXP = prior.prior.dyadic(np.load(mapping)['rounded'])
    base = prior.prior.base
    old = np.load(base.OLD/'operators.npz')
    added = np.load(added_path)
    nt = len(json.loads((base.OLD/'report.json').read_text())['train'])
    p = 1+np.sqrt(1-.85**2)
    expanded,targets = [],[]
    for index in prior.DATA['selected']:
        if index<nt:
            local = np.array([old['operators'][index,b,c] for b,c in base.COMPONENTS])
            x,u = old['points'][index]
            expanded.append(local@base.basis_jets(x,u,26,args.lmax,p))
            targets.append([old['targets'][index,b,c] for b,c in base.COMPONENTS])
        else:
            expanded.append(added['expanded'][index-nt])
            targets.append(added['targets'][index-nt])
    prior.EXPANDED,prior.TARGET = np.array(expanded),np.array(targets)
    prior.SCALE = base.frame_scale(prior.DATA['points'][prior.DATA['selected']],4,p)
    reference = prior.prior.REFERENCE
    with ProcessPoolExecutor(max_workers=16,mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(prior.check,json.loads(reference.read_text())['rows']))
    paths = [Path(__file__),Path(prior.__file__),Path(prior.prior.__file__),reference,
             design/'report.json',design/'exact-check.json',design/'design.npz',mapping,added_path,
             fit/'report.json',fit/'replay.json',fit/'solve.npz']
    report = dict(n=26,lmax=args.lmax,rows=rows,passed=all(r['passed'] for r in rows),gate=1e-9,
                  maxima={key:max(abs(float(r['signed'][key])) for r in rows) for key in ('product_delta','final_delta','recovery_delta')},
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Same16row fitted-vector action check with exact products and100/120 evaluation. Fixed physical scaling; not continuum residuals, full-matrix bounds or convergence.')
    path = fit/'action-check.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Angular fitted-action replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
