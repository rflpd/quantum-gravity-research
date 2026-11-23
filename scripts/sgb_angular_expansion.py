"""Fixed-policy cached-operator expansions for the angular-resolution test."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from sgb_factored_basis import basis_jets

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'data/derived/sgb-added-local-cache-v1'
OUT = ROOT/'data/derived/sgb-angular-expansion-v1'
REFERENCE = ROOT/'data/derived/sgb-factored-fit-v1'
SPOTS = (0,107,108,260)


def initialize():
    global POINTS,OPERATORS,TARGETS
    with np.load(SOURCE/'local-operators.npz') as saved:
        POINTS,OPERATORS,TARGETS = (saved[k] for k in ('points','operators','targets'))


def expand(task):
    index,lmax = task
    x,u = POINTS[index]
    p = 1+np.sqrt(1-.85**2)
    with mp.workdps(100):
        operator = mp.matrix([[mp.mpf(str(v)) for v in row] for row in OPERATORS[index]])
        basis = mp.matrix(basis_jets(x,u,26,lmax,p).tolist())
        matrix = np.array((operator*basis).tolist(),dtype=float)
        target = np.array([float(mp.mpf(str(v))) for v in TARGETS[index]])
    return matrix,target


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lmax',type=int,choices=(26,34),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    mapping = ROOT/f'data/derived/sgb-angular-map-v1/angular-{args.lmax}'
    for directory in (SOURCE,REFERENCE,mapping):
        metadata = json.loads((directory/'report.json').read_text())
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value
    map_report = json.loads((mapping/'report.json').read_text())
    assert map_report['extended']['passed'] and map_report['rounded']['passed']
    assert digest(mapping/'transform.npz')==map_report['array_sha256']
    initialize()
    reference = np.load(REFERENCE/'added.npz')
    assert np.array_equal(reference['points'],POINTS)
    for index in SPOTS:
        matrix,target = expand((index,30))
        assert np.array_equal(matrix,reference['expanded'][index])
        assert np.array_equal(target,reference['targets'][index])
    out = OUT/f'angular-{args.lmax}'
    path = out/'added.npz'
    if not args.verify:
        out.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=8,initializer=initialize) as pool:
        for i,row in enumerate(pool.map(expand,[(i,args.lmax) for i in range(len(POINTS))])):
            rows.append(row)
            if (i+1)%64==0:
                print(f'L={args.lmax}: {i+1}/{len(POINTS)} expansions',flush=True)
    arrays = dict(points=POINTS,expanded=np.array([r[0] for r in rows]),targets=np.array([r[1] for r in rows]))
    assert np.array_equal(arrays['targets'],reference['targets'])
    if args.verify:
        with np.load(path) as saved:
            assert all(np.array_equal(v,saved[k]) for k,v in arrays.items())
    else:
        np.savez_compressed(path,**arrays)
    paths = [Path(__file__),SOURCE/'report.json',SOURCE/'local-operators.npz',REFERENCE/'report.json',REFERENCE/'added.npz',
             mapping/'report.json',mapping/'transform.npz',ROOT/'docs/sgb_angular_test_protocol.json']
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_spectral_precision_audit')]
    report = dict(n=26,lmax=args.lmax,shape=list(arrays['expanded'].shape),reference_spots=list(SPOTS),
                  points_targets_exact=True,array_sha256=digest(path),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='All261 added expansions with100digit cached75digit operators times binary64 basis, rounded binary64. FourL30 reference expansions exact. Full261row reconstruction on verify. No design or fit.')
    if args.verify:
        assert json.loads((out/'report.json').read_text())==report
        print('Full angular expansion reconstruction passed',flush=True)
    else:
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
