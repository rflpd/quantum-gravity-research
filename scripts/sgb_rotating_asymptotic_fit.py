"""Controlled fit with equation-derived asymptotic rows; retain old fits."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

from sgb_rotating_boundaries import boundary_matrix,field_row
from sgb_rotating_pilot import basis_jets,local_maps
from sgb_rotating_fit_diagnostics import COMPONENTS,kappa_row
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-rotating-clustered-v1'
PROBE = ROOT/'data/derived/sgb-kerr-asymptotic-probe-v1/report.json'
OUT = ROOT/'data/derived/sgb-rotating-asymptotic-fit-v1/report.json'


def asymptotic_rows(a,n,lmax):
    rp = 1+np.sqrt(1-a*a)
    ells = list(range(0,lmax+1,2))
    reference = field_row(2,0,0,n,ells)
    rows = []
    for u in np.linspace(-1,1,lmax+3):
        scale = field_row(2,0,u,n,ells)
        rows.extend((scale-reference,rp*field_row(0,0,u,n,ells,1)+scale,
                     rp*field_row(3,0,u,n,ells,1)+scale))
    matrix = np.array(rows)
    norms = np.linalg.norm(matrix,axis=1)
    return matrix[norms>1e-14]/norms[norms>1e-14,None]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    assert json.loads(PROBE.read_text())['passed']
    prior = json.loads((INPUT/'report.json').read_text())
    cache_path = INPUT/'operators.npz'
    assert hashlib.sha256(cache_path.read_bytes()).hexdigest()==prior['hashes'][str(cache_path.relative_to(ROOT))]
    cache = np.load(cache_path)
    a = .85
    rp = 1+np.sqrt(1-a*a)
    nt,ne = len(prior['train']),len(prior['test'])
    target = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets']])
    _,kfun = local_maps()
    rows,fields,changes = [],{},[]
    for n,lmax in ((14,14),(14,18),(18,18)):
        base = boundary_matrix(a,n,lmax)
        ref = kappa_row(a,0,n,lmax,kfun)
        krows = np.array([kappa_row(a,u,n,lmax,kfun)-ref for u in np.linspace(.03,.99,2*lmax+7)])
        krows /= np.linalg.norm(krows,axis=1)[:,None]
        constraints = np.vstack((base,krows,asymptotic_rows(a,n,lmax)))
        null = null_space(constraints,rcond=1e-11)
        op = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['operators']])
        op = np.array([m@basis_jets(x,u,n,lmax,rp) for m,(x,u) in zip(op,cache['points'])])
        reduced = op@null
        field_basis = np.array([basis_jets(x,u,n,lmax,rp) for x,u in prior['field_points']])
        for weighting in ('row_norm','component_rms'):
            mat = reduced[:nt]
            norms = np.linalg.norm(mat,axis=2)
            if weighting=='component_rms':
                norms = np.broadcast_to(np.sqrt(np.mean(norms**2,axis=0)),norms.shape)
            fit = (mat/norms[:,:,None]).reshape(-1,null.shape[1])
            y = (target[:nt]/norms).ravel()
            sol,_,rank,sv = np.linalg.lstsq(fit,y,rcond=1e-11)
            full = null@sol
            residual = op@full-target
            row = dict(n=n,lmax=lmax,weighting=weighting,free=null.shape[1],rank=int(rank),
                       condition=float(sv[0]/sv[-1]),coefficients=full.tolist(),
                       boundary_error=float(np.max(abs(constraints@full))),
                       asymptotic_scale=float(field_row(2,0,0,n,list(range(0,lmax+1,2)))@full))
            for name,sl in (('train',slice(0,nt)),('test',slice(nt,nt+ne)),('edge',slice(nt+ne,None))):
                row[name+'_max'] = float(np.max(abs(residual[sl])))
            fields[(n,lmax,weighting)] = (field_basis@full).reshape(-1,4,6)
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='coefficients'}),flush=True)
        delta = abs(fields[(n,lmax,'row_norm')]-fields[(n,lmax,'component_rms')])
        changes.append(dict(n=n,lmax=lmax,comparison='weights',max_by_derivative=delta.max(axis=(0,1)).tolist()))
    for weighting in ('row_norm','component_rms'):
        for first,second in (((14,14),(14,18)),((14,18),(18,18))):
            delta = abs(fields[(*first,weighting)]-fields[(*second,weighting)])
            changes.append(dict(first=first,second=second,weighting=weighting,
                                max_by_derivative=delta.max(axis=(0,1)).tolist()))
    paths = (Path(__file__),INPUT/'report.json',cache_path,PROBE,
             ROOT/'scripts/sgb_rotating_boundaries.py',ROOT/'scripts/sgb_rotating_pilot.py',
             ROOT/'scripts/sgb_rotating_fit_diagnostics.py',ROOT/'scripts/sgb_rotating_clustered.py')
    report = dict(rows=rows,changes=changes,hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  decision='DIAGNOSTIC_ONLY: reused development points, no global convergence or metric qualification',
                  extra_rows='H3 infinity constant free; rp H1_x+H3=0; rp H4_x+H3=0')
    report = json.loads(json.dumps(report))
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Numerical replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
