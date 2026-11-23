"""Exact-product checks for old rows and all components at six new extremes."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import numpy as np
import sgb_radial_exact_check as prior
from sgb_multiscale_design import OUT, ADDED, ROOT
from sgb_split_radial_design import digest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((OUT/'report.json').read_text())
    for name,value in metadata['hashes'].items():
        assert digest(ROOT/name)==value, name
    assert digest(OUT/'design.npz')==metadata['array_sha256']
    with np.load(OUT/'design.npz') as saved:
        prior.DATA = {k:saved[k] for k in saved.files}
    base = prior.base
    prior.T = np.load(base.MAP/'transform.npz')['rounded']
    prior.T_INT,prior.T_EXP = prior.dyadic(prior.T)
    old = np.load(base.OLD/'operators.npz')
    extra = np.load(base.EXTRA/'added.npz')
    new = np.load(ADDED/'added.npz')
    p = 1+np.sqrt(1-.85**2)
    expanded = []
    for index in prior.DATA['selected']:
        if index<1728:
            local = np.array([old['operators'][index,b,c] for b,c in base.COMPONENTS])
            x,u = old['points'][index]
            expanded.append(local@base.basis_jets(x,u,26,30,p))
        elif index<1989:
            expanded.append(extra['expanded'][index-1728])
        else:
            expanded.append(new['expanded'][index-1989])
    prior.EXPANDED = np.array(expanded)
    prior.SCALE = base.frame_scale(prior.DATA['points'][prior.DATA['selected']],4,p)
    protocol = ROOT/'docs/sgb_multiscale_coverage_protocol.json'
    indices = json.loads(protocol.read_text())['pilot_indices']
    tasks = json.loads(prior.REFERENCE.read_text())['rows']
    tasks += [dict(index=1989+i,component=k) for i in indices for k in range(8)]
    assert len(tasks)==64
    with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(prior.check,tasks))
    paths = [Path(__file__),Path(prior.__file__),OUT/'report.json',OUT/'design.npz',prior.REFERENCE,protocol]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),
                  max_product_entry_error=max(r['relative_product_entry_error'] for r in rows),
                  max_normalized_entry_error=max(r['relative_normalized_entry_error'] for r in rows),
                  max_unit_action_bound=max(r['unit_solver_vector_action_bound'] for r in rows),
                  gates=dict(relative_product_entry=1e-12,relative_normalized_entry=1e-12),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='16 old rows plus all8components at6new pilot extremes. Exact dyadic full-row products;3columns checked at80/100digits. Saved column norms used. Not full-matrix exact certification or fitted physical-action validation.')
    path = OUT/'exact-check.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Coverage exact-row replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
