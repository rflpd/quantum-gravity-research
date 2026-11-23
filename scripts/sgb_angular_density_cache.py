"""Angular24->36 training-density control; preserve old holdout arrays exactly."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import numpy as np
from sgb_rotating_refinement import INPUT as SCALAR,init_worker,assemble
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
PRIOR = ROOT/'data/derived/sgb-rotating-radial-crosscheck-v1'
OUT = ROOT/'data/derived/sgb-angular-density-cache-v1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--workers',type=int,default=16)
    args = parser.parse_args()
    assert 1<=args.workers<=32
    old_report = json.loads((PRIOR/'report.json').read_text())
    old_path = PRIOR/'operators.npz'
    assert sha(old_path)==old_report['hashes'][str(old_path.relative_to(ROOT))]
    old = np.load(old_path)
    assert str(old['scalar_sha256'])==sha(SCALAR)
    radial = .5-.49*np.cos(np.pi*(np.arange(48)+.5)/48)
    angular = .5-.49*np.cos(np.pi*(np.arange(36)+.5)/36)
    train = np.array([(x,u) for x in radial for u in angular])
    nt = len(old_report['train'])
    assert np.array_equal(np.unique(np.array(old_report['train'])[:,0]),radial)
    points = np.concatenate((train,old['points'][nt:]))
    OUT.mkdir(parents=True,exist_ok=True)
    path = OUT/'operators.npz'
    if not path.exists():
        assert not args.verify
        results = []
        with ProcessPoolExecutor(max_workers=args.workers,initializer=init_worker) as pool:
            for i,result in enumerate(pool.map(assemble,train,chunksize=4),1):
                results.append(result)
                if i%128==0 or i==len(train):
                    print(f'Assembled {i}/{len(train)} training points',flush=True)
        np.savez(path,points=points,
                 operators=np.concatenate((np.array([v[0] for v in results]),old['operators'][nt:])),
                 targets=np.concatenate((np.array([v[1] for v in results]),old['targets'][nt:])),
                 scalar_sha256=sha(SCALAR))
    cache = np.load(path)
    assert np.array_equal(cache['points'],points)
    assert str(cache['scalar_sha256'])==sha(SCALAR)
    assert np.array_equal(cache['operators'][len(train):],old['operators'][nt:])
    assert np.array_equal(cache['targets'][len(train):],old['targets'][nt:])
    # Spot reassembly checks cover inner/outer and several angular locations.
    indices = [0,35,36,647,1289,1727,1728,1768]
    init_worker()
    checks = []
    for i in indices:
        op,target = assemble(points[i])
        assert np.allclose(op,cache['operators'][i],rtol=1e-11,atol=1e-12)
        assert np.allclose(target,cache['targets'][i],rtol=1e-11,atol=1e-12)
        checks.append(dict(index=i,operator_max_difference=float(np.max(abs(op-cache['operators'][i]))),
                           source_max_difference=float(np.max(abs(target-cache['targets'][i])))))
    paths = [Path(__file__),SCALAR,old_path,PRIOR/'report.json',path]+[ROOT/'scripts'/p for p in
        ('sgb_rotating_refinement.py','sgb_rotating_pilot.py','sgb_kerr_source.py','sgb_linear_metric_operator.py','sgb_rotating_clustered.py')]
    report = dict(train=train.tolist(),test=old_report['test'],corner=old_report['corner'],
                  spot_reassembly=checks,holdout_arrays_identical=True,
                  scope='Only angular training count24->36; radial48 and generating interval [.01,.99] unchanged. Old holdout operators/targets copied exactly. Spot reassembly, not full independent cache recomputation.',
                  hashes={str(p.relative_to(ROOT)):sha(p) for p in paths})
    target = OUT/'report.json'
    if args.verify:
        compare(json.loads(target.read_text()),report)
        print('Cache provenance and spot replay passed',flush=True)
    else:
        target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(train=len(train),holdout=len(points)-len(train),spot_reassembly=checks)),flush=True)


if __name__=='__main__':
    main()
