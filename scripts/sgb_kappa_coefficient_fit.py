"""Controlled coefficient-space surface-gravity refit using the frozen cache."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

import numpy as np
from scipy.linalg import null_space

from sgb_chebyshev_boundary_fit import boundary_matrix, PRIOR, ROOT
from sgb_kappa_coefficient_rows import coefficient_rows
from sgb_rotating_asymptotic_fit import asymptotic_rows
from sgb_rotating_boundaries import field_row
from sgb_rotating_pilot import basis_jets
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

OUT = ROOT/'data/derived/sgb-kappa-coefficient-fit-v1/report.json'


def hashes(paths):
    return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def fit(verify):
    previous = json.loads((PRIOR/'report.json').read_text())
    cache_path = PRIOR/'operators.npz'
    assert hashes([cache_path])[str(cache_path.relative_to(ROOT))] == previous['hashes'][str(cache_path.relative_to(ROOT))]
    cache = np.load(cache_path)
    a,n,lmax = .85,26,26
    rp = 1+np.sqrt(1-a*a)
    nt,ne = len(previous['train']),len(previous['test'])
    constraints = np.vstack((boundary_matrix(a,n,lmax),coefficient_rows(a,n,lmax),asymptotic_rows(a,n,lmax)))
    null = null_space(constraints,rcond=1e-11)
    op = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['operators']])
    op = np.array([m@basis_jets(x,u,n,lmax,rp) for m,(x,u) in zip(op,cache['points'])])
    target = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets']])
    scale = frame_scale(cache['points'],4,rp)
    mat = (op[:nt]@null)*scale[:nt,:,None]
    rhs = target[:nt]*scale[:nt]
    norms = np.sqrt(np.mean(np.linalg.norm(mat,axis=2)**2,axis=0))
    design = (mat/norms[None,:,None]).reshape(-1,null.shape[1])
    y = (rhs/norms).ravel()
    columns = np.linalg.norm(design,axis=0)
    solution,_,rank,sv = np.linalg.lstsq(design/columns,y,rcond=1e-11)
    full = null@(solution/columns)
    residual = op@full-target
    row = dict(n=n,lmax=lmax,scheme='frame_r4',free=null.shape[1],rank=int(rank),
               condition=float(sv[0]/sv[-1]),coefficients=full.tolist(),
               boundary_error=float(np.max(abs(constraints@full))),
               asymptotic_scale=float(field_row(2,0,0,n,list(range(0,lmax+1,2)))@full))
    for name,sl in (('test',slice(nt,nt+ne)),('corner',slice(nt+ne,None))):
        row[name+'_raw_max'] = float(np.max(abs(residual[sl])))
        row[name+'_frame_r4_max'] = float(np.max(abs(residual[sl]*scale[sl])))
    paths = [Path(__file__),PRIOR/'report.json',cache_path]+[ROOT/'scripts'/p for p in
             ('sgb_chebyshev_boundary_fit.py','sgb_kappa_coefficient_rows.py',
              'sgb_rotating_boundaries.py','sgb_rotating_asymptotic_fit.py','sgb_rotating_pilot.py',
              'sgb_rotating_fit_diagnostics.py','sgb_rotating_decay_weights.py','sgb_rotating_clustered.py')]
    report = dict(rows=[row],change='Only sampled kappa rows replaced with polynomial coefficient constraints relative to Chebyshev boundary fit.',
                  decision='DIAGNOSTIC_ONLY; convergence and horizon regularity not established; no new physics',hashes=hashes(paths))
    if verify:
        compare(json.loads(OUT.read_text()),report)
        print('Fit replay passed',flush=True)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in row.items() if k!='coefficients'},indent=2),flush=True)


def audit(verify):
    import sgb_horizon_constraint_precision as horizon
    import sgb_ingoing_residual_audit as ingoing
    paths = [Path(__file__),OUT]
    for name,module in (('horizon',horizon),('ingoing',ingoing)):
        target = ROOT/f'data/derived/sgb-kappa-coefficient-{name}-audit-v1/report.json'
        argv = [module.__file__]+(['--verify'] if verify else [])
        # Reuse unchanged audit mathematics with distinct input and output paths.
        with patch.object(module,'INPUT',OUT),patch.object(module,'OUT',target),patch.object(sys,'argv',argv):
            module.main()
        paths.extend((Path(module.__file__),target))
    manifest = dict(scope='Unchanged horizon and ingoing audits on coefficient-space kappa fit.',hashes=hashes(paths))
    path = OUT.parent/'audit-manifest.json'
    if verify:
        assert json.loads(path.read_text())==manifest
        print('Audit replays and manifest passed',flush=True)
    else:
        path.write_text(json.dumps(manifest,indent=2)+'\n')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--audit',action='store_true')
    args = parser.parse_args()
    if args.audit:
        audit(args.verify)
    else:
        fit(args.verify)


if __name__=='__main__':
    main()
