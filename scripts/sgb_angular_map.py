"""Fixed-radial angular coordinate maps, preserving the established map gates."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path
from unittest.mock import patch

import numpy as np
import sgb_refined_coordinate_map as prior
from sgb_factored_map import constraints

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-angular-map-v1'
PROTOCOL = ROOT/'docs/sgb_angular_test_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lmax',type=int,choices=(26,34),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    points = np.array([(float(x),float(u)) for x in protocol['validation_x_decimal'] for u in protocol['validation_u_decimal']])
    reference_path = ROOT/'data/derived/sgb-split-design-v1/design.npz'
    reference = np.load(reference_path)['points']
    assert len(points)==18 and len(set(map(tuple,points)))==18
    assert not set(map(tuple,points)).intersection(map(tuple,reference))
    with patch.object(prior,'constraints',lambda a,n,L:constraints(a,26,args.lmax)):
        prior.setup()
    prior.WORKERS = 8
    out = OUT/f'angular-{args.lmax}'
    free = prior.Z.shape[1]
    spots = sorted(set([0,free//2,free-4,free-3,free-2,free-1]))
    path = out/'transform.npz'
    if args.verify:
        old = json.loads((out/'report.json').read_text())
        assert hashlib.sha256(path.read_bytes()).hexdigest()==old['array_sha256']
        with np.load(path) as saved:
            transform = saved['extended']
            assert np.array_equal(saved['rounded'],transform.astype(float))
        assert all(np.array_equal(prior.column(i),transform[:,i]) for i in spots)
    else:
        out.mkdir(parents=True,exist_ok=False)
        blocks = [list(range(i,min(i+32,free))) for i in range(0,free,32)]
        with ProcessPoolExecutor(max_workers=8,mp_context=multiprocessing.get_context('fork')) as pool:
            transform = np.concatenate(list(pool.map(prior.build_block,blocks)),axis=1)
        np.savez_compressed(path,extended=transform,rounded=transform.astype(float))
    print(f'L={args.lmax}: full map gates',flush=True)
    extended,rounded = prior.full_audit(transform),prior.full_audit(transform.astype(float))
    paths = [Path(__file__),Path(prior.__file__),PROTOCOL,reference_path]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_map','sgb_factored_infinity','sgb_kappa_coefficient_rows','sgb_rotating_boundaries','sgb_rotating_clustered')]
    report = dict(n=26,lmax=args.lmax,shape=list(transform.shape),free=free,extended=extended,rounded=rounded,
                  reconstruction_columns=spots,validation_points=points.tolist(),validation_disjoint_from_training=True,
                  array_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same map policy and1e-8 gates, angular degree only. Verification repeats full saved-map gates and six rebuilt columns. No expansions/designs/fits yet; protocol frozen before new fits.')
    if args.verify:
        assert old==report
        print('Angular map verification passed',flush=True)
    else:
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','validation_points')},indent=2),flush=True)
    assert extended['passed'] and rounded['passed']


if __name__=='__main__':
    main()
