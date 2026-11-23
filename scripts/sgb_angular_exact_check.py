"""Established exact-product row gates for fixed-radial angular designs."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path

import numpy as np
import sgb_radial_exact_check as prior

ROOT = prior.ROOT


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lmax',type=int,choices=(26,34),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    out = ROOT/f'data/derived/sgb-angular-design-v1/angular-{args.lmax}'
    mapping = ROOT/f'data/derived/sgb-angular-map-v1/angular-{args.lmax}/transform.npz'
    added_path = ROOT/f'data/derived/sgb-angular-expansion-v1/angular-{args.lmax}/added.npz'
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    metadata = json.loads((out/'report.json').read_text())
    for name,value in metadata['hashes'].items():
        assert digest(ROOT/name)==value
    assert digest(out/'design.npz')==metadata['array_sha256']
    with np.load(out/'design.npz') as saved:
        prior.DATA = {k:saved[k] for k in saved.files}
    prior.T = np.load(mapping)['rounded']
    prior.T_INT,prior.T_EXP = prior.dyadic(prior.T)
    old = np.load(prior.base.OLD/'operators.npz')
    added = np.load(added_path)
    nt = len(json.loads((prior.base.OLD/'report.json').read_text())['train'])
    p = 1+np.sqrt(1-.85**2)
    expanded = []
    for index in prior.DATA['selected']:
        if index<nt:
            local = np.array([old['operators'][index,b,c] for b,c in prior.base.COMPONENTS])
            x,u = old['points'][index]
            expanded.append(local@prior.base.basis_jets(x,u,26,args.lmax,p))
        else:
            expanded.append(added['expanded'][index-nt])
    prior.EXPANDED = np.array(expanded)
    prior.SCALE = prior.base.frame_scale(prior.DATA['points'][prior.DATA['selected']],4,p)
    with ProcessPoolExecutor(max_workers=16,mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(prior.check,json.loads(prior.REFERENCE.read_text())['rows']))
    paths = [Path(__file__),Path(prior.__file__),out/'report.json',out/'design.npz',mapping,added_path,prior.REFERENCE]
    report = dict(n=26,lmax=args.lmax,rows=rows,passed=all(r['passed'] for r in rows),
                  max_product_entry_error=max(r['relative_product_entry_error'] for r in rows),
                  max_normalized_entry_error=max(r['relative_normalized_entry_error'] for r in rows),
                  max_unit_action_bound=max(r['unit_solver_vector_action_bound'] for r in rows),
                  gates=dict(relative_product_entry=1e-12,relative_normalized_entry=1e-12),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Same16prescribed rows, exact dyadic products, three columns each checked at80/100digits. Saved column norms used. Not fitted physical-action validation or full-matrix certification.')
    path = out/'exact-check.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Angular exact-row replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
