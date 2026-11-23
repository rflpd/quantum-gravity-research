"""Fixed radial degree, denser angular sampling, and corner validation."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

from sgb_rotating_refinement import A,INPUT as SCALAR,init_worker,assemble
from sgb_rotating_asymptotic_fit import asymptotic_rows
from sgb_rotating_boundaries import boundary_matrix,field_row
from sgb_rotating_pilot import basis_jets,local_maps
from sgb_rotating_fit_diagnostics import COMPONENTS,kappa_row
from sgb_rotating_clustered import compare
from sgb_rotating_decay_weights import frame_scale
from sgb_derivative_localization import extended_jets,LABELS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-rotating-angular-refinement-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    n = 18
    rp = 1+np.sqrt(1-A*A)
    radial = .5-.49*np.cos(np.pi*(np.arange(32)+.5)/32)
    angular = .5-.49*np.cos(np.pi*(np.arange(24)+.5)/24)
    train = np.array([(x,u) for x in radial for u in angular])
    test = np.array([(x,u) for x in (.027,.211,.459,.683,.887)
                     for u in (-.923,-.537,-.097,.367,.811)])
    corner = np.array([(x,u) for x in (.961,.983,.993,.998,.9995)
                       for u in (-.997,-.981,-.943,.943,.981,.997)])
    points = np.concatenate((train,test,corner))
    xs = np.unique(np.r_[np.linspace(.003,.95,13),.97,.99,.995,.999,1.])
    us = np.unique(np.r_[np.linspace(-1,1,25),-.995,-.99,.99,.995])
    field_points = np.array([(x,u) for x in xs for u in us])
    OUT.mkdir(parents=True,exist_ok=True)
    cache_path = OUT/'operators.npz'
    if not cache_path.exists():
        assert not args.verify
        with ProcessPoolExecutor(max_workers=8,initializer=init_worker) as pool:
            results = list(pool.map(assemble,points,chunksize=4))
        np.savez(cache_path,points=points,operators=np.array([v[0] for v in results]),
                 targets=np.array([v[1] for v in results]),
                 scalar_sha256=hashlib.sha256(SCALAR.read_bytes()).hexdigest())
    cache = np.load(cache_path)
    assert np.array_equal(cache['points'],points)
    assert str(cache['scalar_sha256'])==hashlib.sha256(SCALAR.read_bytes()).hexdigest()
    target = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets']])
    _,kfun = local_maps()
    validation_scale = frame_scale(points,4,rp)
    rows,fields,changes = [],{},[]
    for lmax in (18,22,26):
        base = boundary_matrix(A,n,lmax)
        ref = kappa_row(A,0,n,lmax,kfun)
        krows = np.array([kappa_row(A,u,n,lmax,kfun)-ref for u in np.linspace(.03,.99,2*lmax+7)])
        krows /= np.linalg.norm(krows,axis=1)[:,None]
        constraints = np.vstack((base,krows,asymptotic_rows(A,n,lmax)))
        null = null_space(constraints,rcond=1e-11)
        op = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['operators']])
        op = np.array([m@basis_jets(x,u,n,lmax,rp) for m,(x,u) in zip(op,points)])
        reduced = op@null
        for scheme in (('frame_r4',) if lmax<26 else ('frame_r4','frame_r2','row_norm')):
            scale = np.ones((len(train),8)) if scheme=='row_norm' else frame_scale(train,int(scheme[-1]),rp)
            mat = reduced[:len(train)]*scale[:,:,None]
            rhs = target[:len(train)]*scale
            norms = np.linalg.norm(mat,axis=2)
            if scheme!='row_norm':
                norms = np.broadcast_to(np.sqrt(np.mean(norms**2,axis=0)),norms.shape)
            fit = (mat/norms[:,:,None]).reshape(-1,null.shape[1])
            y = (rhs/norms).ravel()
            columns = np.linalg.norm(fit,axis=0)
            sol,_,rank,sv = np.linalg.lstsq(fit/columns,y,rcond=1e-11)
            full = null@(sol/columns)
            residual = op@full-target
            row = dict(n=n,lmax=lmax,scheme=scheme,rank=int(rank),free=null.shape[1],
                       condition=float(sv[0]/sv[-1]),coefficients=full.tolist(),
                       boundary_error=float(np.max(abs(constraints@full))),
                       asymptotic_scale=float(field_row(2,0,0,n,list(range(0,lmax+1,2)))@full))
            for name,sl in (('test',slice(len(train),len(train)+len(test))),
                            ('corner',slice(len(train)+len(test),None))):
                row[name+'_raw_max'] = float(np.max(abs(residual[sl])))
                row[name+'_frame_r4_max'] = float(np.max(abs(residual[sl]*validation_scale[sl])))
            jets = np.array([(basis_jets(x,u,n,lmax,rp)@full).reshape(4,6) for x,u in field_points])
            fields[(lmax,scheme)] = extended_jets(jets,field_points)
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='coefficients'}),flush=True)
    pairs = (((18,'frame_r4'),(22,'frame_r4')),((22,'frame_r4'),(26,'frame_r4')),
             ((26,'frame_r4'),(26,'frame_r2')),((26,'frame_r4'),(26,'row_norm')))
    for first,second in pairs:
        delta = abs(fields[first]-fields[second])
        maxima = []
        for k,label in enumerate(LABELS):
            i,j = np.unravel_index(np.argmax(delta[:,:,k]),delta[:,:,k].shape)
            maxima.append(dict(derivative=label,maximum=float(delta[i,j,k]),field=int(j)+1,
                               x=float(field_points[i,0]),u=float(field_points[i,1])))
        changes.append(dict(first=first,second=second,maxima=maxima))
    paths = [Path(__file__),SCALAR,cache_path]+[ROOT/'scripts'/p for p in
             ('sgb_rotating_refinement.py','sgb_rotating_asymptotic_fit.py','sgb_rotating_boundaries.py',
              'sgb_rotating_pilot.py','sgb_rotating_fit_diagnostics.py','sgb_rotating_clustered.py',
              'sgb_rotating_decay_weights.py','sgb_derivative_localization.py','sgb_kerr_source.py',
              'sgb_linear_metric_operator.py')]
    report = dict(rows=rows,changes=changes,train=train.tolist(),test=test.tolist(),corner=corner.tolist(),
                  field_points=field_points.tolist(),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  decision='DIAGNOSTIC_ONLY: sampled equations and field derivatives; no global error bound or physical inference')
    report = json.loads(json.dumps(report))
    target_path = OUT/'report.json'
    if args.verify:
        compare(json.loads(target_path.read_text()),report)
        print('Numerical replay passed')
    else:
        target_path.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
