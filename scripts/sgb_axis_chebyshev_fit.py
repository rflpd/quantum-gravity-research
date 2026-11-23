"""Controlled radial-axis node refit using coefficient-space surface gravity."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

import numpy as np
from scipy.linalg import null_space

from sgb_chebyshev_boundary_fit import boundary_matrix as previous_boundary_matrix, PRIOR, ROOT
from sgb_kappa_coefficient_rows import coefficient_rows
from sgb_rotating_asymptotic_fit import asymptotic_rows
from sgb_rotating_boundaries import field_row
from sgb_rotating_pilot import basis_jets
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

OUT = ROOT/'data/derived/sgb-axis-chebyshev-fit-v1/report.json'


def boundary_matrix(a,n,lmax):
    original = previous_boundary_matrix(a,n,lmax)
    ells = list(range(0,lmax+1,2))
    def axis_rows(nodes):
        matrix = np.array([field_row(2,x,1,n,ells)-field_row(3,x,1,n,ells) for x in nodes])
        return matrix/np.linalg.norm(matrix,axis=1)[:,None]
    old = axis_rows(np.linspace(0,1,n+1))
    assert np.array_equal(original[-(n+1):],old)
    new = axis_rows((1-np.cos(np.pi*np.arange(n+1)/n))/2)
    return np.vstack((original[:-(n+1)],new))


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
    report = dict(rows=[row],change='Only radial axis nodes changed from equispaced to Chebyshev-Lobatto relative to coefficient-kappa fit.',
                  decision='DIAGNOSTIC_ONLY; convergence and horizon regularity not established; no new physics',hashes=hashes(paths))
    if verify:
        compare(json.loads(OUT.read_text()),report)
        print('Fit replay passed',flush=True)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in row.items() if k!='coefficients'},indent=2),flush=True)


def audit(verify):
    import sgb_axis_constraint_audit as axis
    import sgb_horizon_constraint_precision as horizon
    import sgb_ingoing_residual_audit as ingoing
    paths = [Path(__file__),OUT]
    axis_target = ROOT/'data/derived/sgb-axis-chebyshev-axis-audit-v1/report.json'
    argv = [axis.__file__]+(['--verify'] if verify else [])
    with patch.object(axis,'INPUTS',[OUT]),patch.object(axis,'OUT',axis_target),patch.object(sys,'argv',argv):
        axis.main()
    paths.extend((Path(axis.__file__),axis_target))
    for name,module in (('horizon',horizon),('ingoing',ingoing)):
        target = ROOT/f'data/derived/sgb-axis-chebyshev-{name}-audit-v1/report.json'
        argv = [module.__file__]+(['--verify'] if verify else [])
        # Reuse unchanged audit mathematics with distinct input and output paths.
        with patch.object(module,'INPUT',OUT),patch.object(module,'OUT',target),patch.object(sys,'argv',argv):
            module.main()
        paths.extend((Path(module.__file__),target))
    manifest = dict(scope='Unchanged axis, horizon and ingoing audits on radial-axis Chebyshev fit.',hashes=hashes(paths))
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
