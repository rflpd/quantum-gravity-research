"""One-factor boundary-node experiment at fixed degree26/26 and cached data."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

from sgb_rotating_boundaries import field_row
from sgb_rotating_asymptotic_fit import asymptotic_rows
from sgb_rotating_pilot import basis_jets,local_maps
from sgb_rotating_fit_diagnostics import COMPONENTS,kappa_row
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
PRIOR = ROOT/'data/derived/sgb-rotating-radial-crosscheck-v1'
OUT = ROOT/'data/derived/sgb-chebyshev-boundary-fit-v1/report.json'


def boundary_matrix(a,n,lmax):
    rp = 1+np.sqrt(1-a*a)
    ells = list(range(0,lmax+1,2))
    rows = []
    for u in np.cos(np.pi*np.arange(lmax+3)/(lmax+2)):
        b = [field_row(i,0,u,n,ells) for i in range(4)]
        d3 = field_row(2,0,u,n,ells,1)
        rows.extend((b[0],b[1]-rp*d3/2,b[2]+rp*d3,b[3]+rp*d3))
        h = [field_row(i,1,u,n,ells) for i in range(4)]
        rows.append((rp*rp+a*a*u*u)*h[0]-a*a*(1-u*u)*(2*h[1]-h[3]))
        ref = field_row(1,1,0,n,ells)-field_row(3,1,0,n,ells)
        rows.append(h[1]-h[3]-ref)
    # Leave the original radial axis samples unchanged for this controlled test.
    for x in np.linspace(0,1,n+1):
        rows.append(field_row(2,x,1,n,ells)-field_row(3,x,1,n,ells))
    matrix = np.array(rows)
    norms = np.linalg.norm(matrix,axis=1)
    return matrix[norms>1e-14]/norms[norms>1e-14,None]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    previous = json.loads((PRIOR/'report.json').read_text())
    cache_path = PRIOR/'operators.npz'
    assert hashlib.sha256(cache_path.read_bytes()).hexdigest()==previous['hashes'][str(cache_path.relative_to(ROOT))]
    cache = np.load(cache_path)
    a,n,lmax = .85,26,26
    rp = 1+np.sqrt(1-a*a)
    nt,ne = len(previous['train']),len(previous['test'])
    _,kfun = local_maps()
    ref = kappa_row(a,0,n,lmax,kfun)
    krows = np.array([kappa_row(a,u,n,lmax,kfun)-ref for u in np.linspace(.03,.99,2*lmax+7)])
    krows /= np.linalg.norm(krows,axis=1)[:,None]
    constraints = np.vstack((boundary_matrix(a,n,lmax),krows,asymptotic_rows(a,n,lmax)))
    null = null_space(constraints,rcond=1e-11)
    op = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['operators']])
    op = np.array([m@basis_jets(x,u,n,lmax,rp) for m,(x,u) in zip(op,cache['points'])])
    target = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets']])
    scale = frame_scale(cache['points'],4,rp)
    mat = (op[:nt]@null)*scale[:nt,:,None]
    rhs = target[:nt]*scale[:nt]
    norms = np.sqrt(np.mean(np.linalg.norm(mat,axis=2)**2,axis=0))
    fit = (mat/norms[None,:,None]).reshape(-1,null.shape[1])
    y = (rhs/norms).ravel()
    columns = np.linalg.norm(fit,axis=0)
    solution,_,rank,sv = np.linalg.lstsq(fit/columns,y,rcond=1e-11)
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
             ('sgb_rotating_boundaries.py','sgb_rotating_asymptotic_fit.py','sgb_rotating_pilot.py',
              'sgb_rotating_fit_diagnostics.py','sgb_rotating_decay_weights.py','sgb_rotating_clustered.py')]
    report = dict(rows=[row],change='Only original angular boundary nodes changed from equispaced to Chebyshev-Lobatto; axis, kappa and extra asymptotic samples unchanged.',
                  decision='DIAGNOSTIC_ONLY pending horizon leakage and ingoing audits; no physical qualification',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Numerical replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in row.items() if k!='coefficients'},indent=2))


if __name__=='__main__':
    main()
