"""Clustered collocation and field stability study; no physical qualification."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

from sgb_rotating_refinement import A, INPUT, init_worker, assemble
from sgb_rotating_pilot import basis_jets, local_maps
from sgb_rotating_boundaries import boundary_matrix
from sgb_rotating_fit_diagnostics import COMPONENTS, kappa_row

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-rotating-clustered-v1'


def compare(left,right):
    assert type(left) is type(right)
    if isinstance(left,dict):
        assert left.keys()==right.keys()
        for key in left:
            compare(left[key],right[key])
    elif isinstance(left,list):
        assert len(left)==len(right)
        for a,b in zip(left,right):
            compare(a,b)
    elif isinstance(left,float):
        assert np.isclose(left,right,atol=1e-10,rtol=1e-8), (left,right)
    else:
        assert left==right


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    rp = 1+np.sqrt(1-A*A)
    radial = .5-.49*np.cos(np.pi*(np.arange(32)+.5)/32)
    angular = .5-.49*np.cos(np.pi*(np.arange(18)+.5)/18)
    train = np.array([(x,u) for x in radial for u in angular])
    test = np.array([(x,u) for x in (.057,.193,.367,.581,.797,.931)
                     for u in (-.943,-.687,-.311,.107,.487,.829,.967)])
    edge = np.array([(x,u) for x in (.007,.982,.997) for u in (.007,.483,.995)])
    points = np.concatenate((train,test,edge))
    field_points = np.array([(x,u) for x in np.linspace(.015,1,13)
                            for u in np.linspace(-1,1,15)])
    OUT.mkdir(parents=True,exist_ok=True)
    cache_path = OUT/'operators.npz'
    if not cache_path.exists():
        assert not args.verify
        with ProcessPoolExecutor(max_workers=8,initializer=init_worker) as pool:
            results = list(pool.map(assemble,points,chunksize=4))
        np.savez(cache_path,points=points,operators=np.array([v[0] for v in results]),
                 targets=np.array([v[1] for v in results]),
                 scalar_sha256=hashlib.sha256(INPUT.read_bytes()).hexdigest())
    cache = np.load(cache_path)
    assert np.array_equal(cache['points'],points)
    assert str(cache['scalar_sha256'])==hashlib.sha256(INPUT.read_bytes()).hexdigest()
    rhs = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets']])
    _,kfun = local_maps()
    rows,fields = [],{}
    for n,lmax in ((10,14),(14,14),(10,18),(14,18),(18,18)):
        base = boundary_matrix(A,n,lmax)
        ref = kappa_row(A,0,n,lmax,kfun)
        extra = np.array([kappa_row(A,u,n,lmax,kfun)-ref
                          for u in np.linspace(.03,.99,2*lmax+7)])
        extra /= np.linalg.norm(extra,axis=1)[:,None]
        null = null_space(np.vstack((base,extra)),rcond=1e-11)
        op = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['operators']])
        op = np.array([m@basis_jets(x,u,n,lmax,rp) for m,(x,u) in zip(op,points)])
        reduced = op@null
        field_basis = np.array([basis_jets(x,u,n,lmax,rp) for x,u in field_points])
        for weighting in ('row_norm','component_rms'):
            mat = reduced[:len(train)]
            norms = np.linalg.norm(mat,axis=2)
            if weighting=='component_rms':
                norms = np.broadcast_to(np.sqrt(np.mean(norms**2,axis=0)),norms.shape)
            assert np.min(norms)>0
            fit = (mat/norms[:,:,None]).reshape(-1,null.shape[1])
            y = (rhs[:len(train)]/norms).ravel()
            sol,_,rank,sv = np.linalg.lstsq(fit,y,rcond=1e-11)
            full = null@sol
            residual = op@full-rhs
            row = dict(n=n,lmax=lmax,weighting=weighting,rank=int(rank),free=null.shape[1],
                       condition=float(sv[0]/sv[-1]),coefficients=full.tolist(),
                       boundary_error=float(np.max(abs(base@full))),
                       kappa_peak_to_peak=float(np.ptp([kappa_row(A,u,n,lmax,kfun)@full
                                                     for u in np.linspace(-.999,.999,53)])))
            for label,sl in (('train',slice(0,len(train))),
                             ('test',slice(len(train),len(train)+len(test))),
                             ('edge',slice(len(train)+len(test),None))):
                row[label+'_max'] = float(np.max(abs(residual[sl])))
                row[label+'_scaled_max'] = float(np.max(abs(residual[sl])/(1+abs(rhs[sl]))))
            fields[(n,lmax,weighting)] = (field_basis@full).reshape(-1,4,6)
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='coefficients'}),flush=True)
    changes = []
    pairs = (((10,14),(14,14)),((10,14),(10,18)),((14,14),(14,18)),
             ((10,18),(14,18)),((14,18),(18,18)))
    for weighting in ('row_norm','component_rms'):
        for first,second in pairs:
            delta = abs(fields[(*first,weighting)]-fields[(*second,weighting)])
            changes.append(dict(first=first,second=second,weighting=weighting,
                                max_by_derivative=delta.max(axis=(0,1)).tolist()))
    for n,lmax in ((10,14),(14,14),(10,18),(14,18),(18,18)):
        delta = abs(fields[(n,lmax,'row_norm')]-fields[(n,lmax,'component_rms')])
        changes.append(dict(n=n,lmax=lmax,comparison='weights',max_by_derivative=delta.max(axis=(0,1)).tolist()))
    paths = [Path(__file__),INPUT,cache_path]+[ROOT/'scripts'/p for p in
             ('sgb_rotating_refinement.py','sgb_rotating_pilot.py','sgb_rotating_boundaries.py',
              'sgb_rotating_fit_diagnostics.py','sgb_kerr_source.py','sgb_linear_metric_operator.py')]
    report = dict(rows=rows,changes=changes,field_points=field_points.tolist(),
                  derivative_order=['value','r','u','rr','ru','uu'],
                  train=train.tolist(),test=test.tolist(),edge=edge.tolist(),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  decision='DIAGNOSTIC_ONLY: finite samples and inherited field equations; no global error bound or physical inference',
                  replay=dict(atol=1e-10,rtol=1e-8,scope='Refit from hashed cache; discrete metadata exact'))
    # Normalize tuples to their persisted JSON representation before replay checks.
    report = json.loads(json.dumps(report))
    target = OUT/'report.json'
    if args.verify:
        compare(json.loads(target.read_text()),report)
        print('Numerical replay passed')
    else:
        target.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
