"""Decay weighting versus column equilibration with fresh exterior checks."""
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

ROOT = Path(__file__).resolve().parents[1]
PRIOR = ROOT/'data/derived/sgb-rotating-clustered-v1'
OUT = ROOT/'data/derived/sgb-rotating-decay-weights-v1'


def frame_scale(points,power,rp):
    radius = rp/points[:,0]
    sine = np.sqrt(1-points[:,1]**2)
    factors = np.ones((len(points),8))
    factors[:,1] = radius*sine
    factors[:,4] = radius/sine
    factors[:,5] = sine/radius
    factors[:,7] = 1/(radius*sine)
    return factors*radius[:,None]**power


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    old = json.loads((PRIOR/'report.json').read_text())
    prior_cache = PRIOR/'operators.npz'
    assert hashlib.sha256(prior_cache.read_bytes()).hexdigest()==old['hashes'][str(prior_cache.relative_to(ROOT))]
    cache = np.load(prior_cache)
    fresh = np.array([(x,u) for x in (.003,.043,.167,.433,.733,.973,.999)
                      for u in (-.983,-.627,-.173,.419,.937)])
    OUT.mkdir(parents=True,exist_ok=True)
    fresh_path = OUT/'fresh.npz'
    if not fresh_path.exists():
        assert not args.verify
        with ProcessPoolExecutor(max_workers=8,initializer=init_worker) as pool:
            results = list(pool.map(assemble,fresh,chunksize=2))
        np.savez(fresh_path,points=fresh,operators=np.array([v[0] for v in results]),
                 targets=np.array([v[1] for v in results]),
                 scalar_sha256=hashlib.sha256(SCALAR.read_bytes()).hexdigest())
    new = np.load(fresh_path)
    assert np.array_equal(new['points'],fresh)
    assert str(new['scalar_sha256'])==hashlib.sha256(SCALAR.read_bytes()).hexdigest()
    nt = len(old['train'])
    points = np.concatenate((cache['points'][:nt],fresh))
    operators = np.concatenate((cache['operators'][:nt],new['operators']))
    sources = np.concatenate((cache['targets'][:nt],new['targets']))
    target = np.array([[m[b,c] for b,c in COMPONENTS] for m in sources])
    rp = 1+np.sqrt(1-A*A)
    _,kfun = local_maps()
    rows,fields,changes = [],{},[]
    validation_scale = frame_scale(points,4,rp)
    for n,lmax in ((14,18),(18,18)):
        base = boundary_matrix(A,n,lmax)
        ref = kappa_row(A,0,n,lmax,kfun)
        krows = np.array([kappa_row(A,u,n,lmax,kfun)-ref for u in np.linspace(.03,.99,2*lmax+7)])
        krows /= np.linalg.norm(krows,axis=1)[:,None]
        constraints = np.vstack((base,krows,asymptotic_rows(A,n,lmax)))
        null = null_space(constraints,rcond=1e-11)
        op = np.array([[m[b,c] for b,c in COMPONENTS] for m in operators])
        op = np.array([m@basis_jets(x,u,n,lmax,rp) for m,(x,u) in zip(op,points)])
        reduced = op@null
        field_basis = np.array([basis_jets(x,u,n,lmax,rp) for x,u in old['field_points']])
        for scheme in ('component_rms','frame_r2','frame_r4'):
            scale = np.ones((nt,8)) if scheme=='component_rms' else frame_scale(points[:nt],int(scheme[-1]),rp)
            mat = reduced[:nt]*scale[:,:,None]
            rhs = target[:nt]*scale
            norms = np.sqrt(np.mean(np.linalg.norm(mat,axis=2)**2,axis=0))
            fit = (mat/norms[None,:,None]).reshape(-1,null.shape[1])
            y = (rhs/norms).ravel()
            for equilibrate in (False,True):
                columns = np.linalg.norm(fit,axis=0) if equilibrate else np.ones(null.shape[1])
                sol,_,rank,sv = np.linalg.lstsq(fit/columns,y,rcond=1e-11)
                full = null@(sol/columns)
                residual = op@full-target
                row = dict(n=n,lmax=lmax,scheme=scheme,equilibrated=equilibrate,
                           rank=int(rank),free=null.shape[1],condition=float(sv[0]/sv[-1]),
                           asymptotic_scale=float(field_row(2,0,0,n,list(range(0,lmax+1,2)))@full),
                           fresh_raw_max=float(np.max(abs(residual[nt:]))),
                           fresh_frame_r4_max=float(np.max(abs(residual[nt:]*validation_scale[nt:]))),
                           boundary_error=float(np.max(abs(constraints@full))),coefficients=full.tolist())
                fields[(n,scheme,equilibrate)] = (field_basis@full).reshape(-1,4,6)
                rows.append(row)
                print(json.dumps({k:v for k,v in row.items() if k!='coefficients'}),flush=True)
            delta = abs(fields[(n,scheme,False)]-fields[(n,scheme,True)])
            changes.append(dict(n=n,scheme=scheme,comparison='column_equilibration',
                                max_by_derivative=delta.max(axis=(0,1)).tolist()))
        delta = abs(fields[(n,'frame_r2',True)]-fields[(n,'frame_r4',True)])
        changes.append(dict(n=n,comparison='frame_r2_vs_r4',max_by_derivative=delta.max(axis=(0,1)).tolist()))
    for scheme in ('component_rms','frame_r2','frame_r4'):
        delta = abs(fields[(14,scheme,True)]-fields[(18,scheme,True)])
        changes.append(dict(scheme=scheme,comparison='radial_14_vs_18',max_by_derivative=delta.max(axis=(0,1)).tolist()))
    paths = [Path(__file__),prior_cache,PRIOR/'report.json',fresh_path,SCALAR]+[ROOT/'scripts'/p for p in
             ('sgb_rotating_asymptotic_fit.py','sgb_rotating_refinement.py','sgb_rotating_pilot.py',
              'sgb_rotating_boundaries.py','sgb_rotating_fit_diagnostics.py','sgb_rotating_clustered.py',
              'sgb_kerr_source.py','sgb_linear_metric_operator.py')]
    report = dict(rows=rows,changes=changes,fresh_points=fresh.tolist(),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Asymptotic frame factors only, not an exact local tetrad near horizon. Weight changes alter objective; column scaling is a numerical control. No physical qualification.')
    target_path = OUT/'report.json'
    if args.verify:
        compare(json.loads(target_path.read_text()),report)
        print('Numerical replay passed')
    else:
        target_path.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
