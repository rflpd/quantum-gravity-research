"""Prepare degree22/30 maps and added expansions with the degree26 policy."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing
from pathlib import Path
from unittest.mock import patch
import mpmath as mp
import numpy as np
import sgb_refined_coordinate_map as mapping
from sgb_factored_map import constraints
from sgb_factored_basis import basis_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'data/derived/sgb-added-local-cache-v1'
OUT = ROOT/'data/derived/sgb-split-radial-inputs-v1'


def initialize(n):
    global DEGREE,POINTS,OPERATORS,TARGETS
    DEGREE = n
    with np.load(SOURCE/'local-operators.npz') as saved:
        POINTS,OPERATORS,TARGETS = (saved[k] for k in ('points','operators','targets'))


def expand(index):
    x,u = POINTS[index]
    p = 1+np.sqrt(1-.85**2)
    with mp.workdps(100):
        operator = mp.matrix([[mp.mpf(str(v)) for v in row] for row in OPERATORS[index]])
        basis = mp.matrix(basis_jets(x,u,DEGREE,30,p).tolist())
        matrix = np.array((operator*basis).tolist(),dtype=float)
        target = np.array([float(mp.mpf(str(v))) for v in TARGETS[index]])
    return matrix,target


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n',type=int,choices=(22,30),required=True)
    parser.add_argument('--workers',type=int,default=8)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    assert 1<=args.workers<=16
    out = OUT/f'degree-{args.n}'
    if not args.verify:
        out.mkdir(parents=True,exist_ok=False)
    source = json.loads((SOURCE/'report.json').read_text())
    key = str((SOURCE/'local-operators.npz').relative_to(ROOT))
    assert hashlib.sha256((ROOT/key).read_bytes()).hexdigest()==source['hashes'][key]
    with patch.object(mapping,'constraints',lambda a,n,L:constraints(a,args.n,L)):
        mapping.setup()
    mapping.WORKERS = args.workers
    free = mapping.Z.shape[1]
    assert free=={22:1291,30:1795}[args.n]
    map_path = out/'transform.npz'
    spots = sorted(set([0,free//2,free-4,free-3,free-2,free-1]))
    if args.verify:
        previous = json.loads((out/'report.json').read_text())
        for relative,digest in previous['hashes'].items():
            assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==digest
        with np.load(map_path) as saved:
            transform = saved['extended']
            assert np.array_equal(saved['rounded'],transform.astype(float))
        for i in spots:
            assert np.array_equal(mapping.column(i),transform[:,i])
    else:
        blocks = [list(range(i,min(i+32,free))) for i in range(0,free,32)]
        with ProcessPoolExecutor(max_workers=args.workers,mp_context=multiprocessing.get_context('fork')) as pool:
            transform = np.concatenate(list(pool.map(mapping.build_block,blocks)),axis=1)
        np.savez_compressed(map_path,extended=transform,rounded=transform.astype(float))
    print(f'n={args.n}: built map, checking all gates',flush=True)
    extended,rounded = mapping.full_audit(transform),mapping.full_audit(transform.astype(float))
    gate = dict(n=args.n,free=free,gate=1e-8,extended=extended,rounded=rounded)
    if not args.verify:
        (out/'map-gate.json').write_text(json.dumps(gate,indent=2)+'\n')
    else:
        compare(json.loads((out/'map-gate.json').read_text()),gate)
    if not (extended['passed'] and rounded['passed']):
        print(json.dumps(gate,indent=2))
        raise SystemExit('Map gate failed; expansion not started')
    initialize(args.n)
    added_path = out/'added.npz'
    if args.verify:
        with np.load(added_path) as saved:
            assert np.array_equal(saved['points'],POINTS)
            for i in (0,107,108,260):
                matrix,target = expand(i)
                assert np.array_equal(matrix,saved['expanded'][i])
                assert np.array_equal(target,saved['targets'][i])
    else:
        with ProcessPoolExecutor(max_workers=args.workers,initializer=initialize,initargs=(args.n,)) as pool:
            rows = list(pool.map(expand,range(len(POINTS))))
        np.savez_compressed(added_path,points=POINTS,expanded=np.array([r[0] for r in rows]),targets=np.array([r[1] for r in rows]))
    print(f'n={args.n}: added rows ready',flush=True)
    paths = [Path(__file__),Path(mapping.__file__),SOURCE/'report.json',SOURCE/'local-operators.npz',map_path,added_path,out/'map-gate.json']
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_map','sgb_factored_basis','sgb_factored_infinity','sgb_kappa_coefficient_rows','sgb_rotating_boundaries','sgb_spectral_precision_audit','sgb_rotating_clustered')]
    report = dict(n=args.n,lmax=30,free=free,added_points=len(POINTS),map_gate=gate,reconstruction_columns=spots,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same degree26 map-construction policy and added100digit expansion of75digit cached operators into binary64 basis. No design, fit or convergence. Verify: whole saved-map gates, six rebuilt columns, four fresh expansions and hashes.')
    if args.verify:
        compare(previous,report)
        print('Radial inputs verification passed')
    else:
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2))


if __name__=='__main__':
    main()
