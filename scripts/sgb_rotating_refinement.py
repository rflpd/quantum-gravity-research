"""Separate radial/angular refinement on newly assembled exterior points."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

from sgb_rotating_pilot import INPUT, basis_jets, local_maps
from sgb_rotating_boundaries import boundary_matrix
from sgb_rotating_fit_diagnostics import COMPONENTS, NAMES, kappa_row
from sgb_kerr_source import metric_function, source
from sgb_linear_metric_operator import linear_action

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-rotating-refinement-v1'
A = .85


def init_worker():
    global BACKGROUND, MAPPING, COEFFICIENTS
    BACKGROUND = metric_function()
    MAPPING = local_maps()[0]
    scalar = json.loads(INPUT.read_text())
    COEFFICIENTS = {int(k):np.array(v) for row in scalar['results'] if row['a']==A
                    for k,v in row['coefficients128'].items()}


def assemble(point):
    x,u = point
    r = (1+np.sqrt(1-A*A))/x
    bg = np.asarray(BACKGROUND(A,r,u),dtype=float)
    mapping = np.asarray(MAPPING(A,r,u),dtype=float)
    op = np.stack([linear_action(bg,mapping[:,j]) for j in range(24)],axis=-1)
    sg = source(BACKGROUND,A,r,u,COEFFICIENTS)[0]
    return op, sg-.5*np.trace(sg)*np.eye(4)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--workers',type=int,default=8)
    args = parser.parse_args()
    assert 1<=args.workers<=32
    rp = 1+np.sqrt(1-A*A)
    # Fixed before seeing results; positive-angle training exploits even parity.
    train = np.array([(x,u) for x in np.linspace(.035,.965,18)
                      for u in np.linspace(.025,.975,10)])
    test = np.array([(x,u) for x in (.079,.217,.403,.619,.823,.947)
                     for u in (-.917,-.573,-.139,.263,.719,.953)])
    edge = np.array([(x,u) for x in (.012,.985,.995) for u in (.011,.547,.991)])
    points = np.concatenate((train,test,edge))
    OUT.mkdir(parents=True,exist_ok=True)
    cache_path = OUT/'operators.npz'
    if not cache_path.exists():
        assert not args.verify
        with ProcessPoolExecutor(max_workers=args.workers,initializer=init_worker) as pool:
            results = list(pool.map(assemble,points,chunksize=4))
        np.savez(cache_path,points=points,operators=np.array([r[0] for r in results]),
                 targets=np.array([r[1] for r in results]),
                 scalar_sha256=hashlib.sha256(INPUT.read_bytes()).hexdigest())
    cache = np.load(cache_path)
    assert np.array_equal(cache['points'],points)
    assert str(cache['scalar_sha256'])==hashlib.sha256(INPUT.read_bytes()).hexdigest()
    target = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets']])
    _,kfun = local_maps()
    rows = []
    for n,lmax in ((6,6),(10,6),(6,10),(10,10),(14,10),(10,14)):
        base = boundary_matrix(A,n,lmax)
        ref = kappa_row(A,0,n,lmax,kfun)
        extra = np.array([kappa_row(A,u,n,lmax,kfun)-ref
                          for u in np.linspace(.03,.99,2*lmax+7)])
        extra /= np.linalg.norm(extra,axis=1)[:,None]
        null = null_space(np.vstack((base,extra)),rcond=1e-11)
        ops = np.array([cache['operators'][i]@basis_jets(x,u,n,lmax,rp)
                        for i,(x,u) in enumerate(points)])
        op = np.array([[m[b,c] for b,c in COMPONENTS] for m in ops])
        reduced = op@null
        for weighting in ('row_norm','component_rms'):
            mat = reduced[:len(train)]
            norms = np.linalg.norm(mat,axis=2)
            if weighting=='component_rms':
                norms = np.broadcast_to(np.sqrt(np.mean(norms**2,axis=0)),norms.shape)
            assert np.min(norms)>0
            fit = (mat/norms[:,:,None]).reshape(-1,null.shape[1])
            y = (target[:len(train)]/norms).ravel()
            sol,_,rank,sv = np.linalg.lstsq(fit,y,rcond=1e-11)
            full = null@sol
            residual = op@full-target
            row = dict(n=n,lmax=lmax,weighting=weighting,free=null.shape[1],rank=int(rank),
                       condition=float(sv[0]/sv[-1]),boundary_error=float(np.max(abs(base@full))),
                       kappa_peak_to_peak=float(np.ptp([kappa_row(A,u,n,lmax,kfun)@full
                                                     for u in np.linspace(-.997,.997,47)])),
                       coefficients=full.tolist())
            for label,sl in (('train',slice(0,len(train))),
                             ('test',slice(len(train),len(train)+len(test))),
                             ('edge',slice(len(train)+len(test),None))):
                row[label+'_max'] = float(np.max(abs(residual[sl])))
                row[label+'_scaled_max'] = float(np.max(abs(residual[sl])/(1+abs(target[sl]))))
                row[label+'_components'] = dict(zip(NAMES,map(float,np.max(abs(residual[sl]),axis=0))))
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='coefficients' and not k.endswith('_components')}),flush=True)
    paths = [Path(__file__),INPUT,cache_path]+[ROOT/'scripts'/p for p in
             ('sgb_rotating_pilot.py','sgb_rotating_boundaries.py','sgb_rotating_fit_diagnostics.py',
              'sgb_kerr_source.py','sgb_linear_metric_operator.py')]
    report = dict(a=A,train=train.tolist(),test=test.tolist(),edge=edge.tolist(),rows=rows,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  decision='DIAGNOSTIC_ONLY: finite exterior samples, inherited equations/boundaries; no physical qualification',
                  verify_scope='Re-solves fits from hashed cache, does not rebuild cache')
    target_path = OUT/'report.json'
    if args.verify:
        assert json.loads(target_path.read_text())==report
    else:
        target_path.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
