"""Degree-specific expansion of frozen added-point local operators."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from sgb_rotating_pilot import basis_jets

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'data/derived/sgb-added-local-cache-v1'
OUT = ROOT/'data/derived/sgb-covered-radial-expansion-v1'


def initialize():
    global POINTS, OPERATORS, TARGETS
    with np.load(SOURCE/'local-operators.npz') as cache:
        POINTS,OPERATORS,TARGETS = (cache[k] for k in ('points','operators','targets'))


def expand(task):
    n,index = task
    x,u = POINTS[index]
    rp = 1+np.sqrt(1-.85**2)
    with mp.workdps(100):
        operator = mp.matrix([[mp.mpf(str(v)) for v in row] for row in OPERATORS[index]])
        basis = mp.matrix(basis_jets(x,u,n,30,rp).tolist())
        matrix = np.array((operator*basis).tolist(),dtype=float)
        target = np.array([float(mp.mpf(str(v))) for v in TARGETS[index]])
    return matrix,target


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((SOURCE/'report.json').read_text())
    for relative,expected in metadata['hashes'].items():
        assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==expected
    initialize()
    assert len(POINTS)==261
    if args.verify:
        report = json.loads((OUT/'report.json').read_text())
        for relative,expected in report['hashes'].items():
            assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==expected
        for n in (22,26,30):
            with np.load(OUT/f'degree-{n}.npz') as saved:
                for index in (0,107,108,260):
                    matrix,target = expand((n,index))
                    assert np.array_equal(matrix,saved['expanded'][index])
                    assert np.array_equal(target,saved['targets'][index])
        print('Hashes and twelve fresh expansions passed; no fit rerun.')
        return
    OUT.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=16,initializer=initialize) as pool:
        for n in (22,26,30):
            rows = list(pool.map(expand,[(n,i) for i in range(len(POINTS))]))
            np.savez_compressed(OUT/f'degree-{n}.npz',points=POINTS,
                                expanded=np.array([r[0] for r in rows]),targets=np.array([r[1] for r in rows]))
            print(f'Expanded degree {n}: {len(rows)} points',flush=True)
    originals = [ROOT/'data/derived'/p/'extra-rows.npz' for p in ('sgb-coverage-layers-v1','sgb-axis-layers-v1')]
    with np.load(OUT/'degree-26.npz') as ref:
        original = [np.load(p) for p in originals]
        assert np.array_equal(ref['expanded'],np.concatenate([a['hp'] for a in original]))
        assert np.array_equal(ref['targets'],np.concatenate([a['hp_target'] for a in original]))
    paths = [Path(__file__),ROOT/'scripts/sgb_rotating_pilot.py',SOURCE/'report.json',SOURCE/'local-operators.npz']+originals
    paths += [OUT/f'degree-{n}.npz' for n in (22,26,30)]
    report = dict(degrees=[22,26,30],lmax=30,points=261,degree26_reference_exact=True,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='100digit expansion of fixed75digit local operators into each binary64 basis; double output. Same ordered261 points at all degrees. No refit or changed coverage.')
    (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
