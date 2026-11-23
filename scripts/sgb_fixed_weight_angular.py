"""Angular sequence with numeric component weights frozen to degree26."""
import argparse
import hashlib
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import null_space

from sgb_axis_chebyshev_fit import boundary_matrix, PRIOR, ROOT
from sgb_kappa_coefficient_rows import coefficient_rows
from sgb_rotating_asymptotic_fit import asymptotic_rows
from sgb_rotating_boundaries import field_row
from sgb_rotating_pilot import basis_jets
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

BASE = ROOT/'data/derived/sgb-fixed-weight-angular-v1'


def hashes(paths):
    return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def fit(args):
    lmax,verify = args
    OUT = BASE/f'degree-{lmax}.json'
    previous = json.loads((PRIOR/'report.json').read_text())
    cache_path = PRIOR/'operators.npz'
    assert hashes([cache_path])[str(cache_path.relative_to(ROOT))] == previous['hashes'][str(cache_path.relative_to(ROOT))]
    cache = np.load(cache_path)
    a,n = .85,26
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
    native_norms = norms.copy()
    if lmax!=26:
        norms = np.array(json.loads((BASE/'weights.json').read_text())['component_norms'])
    design = (mat/norms[None,:,None]).reshape(-1,null.shape[1])
    y = (rhs/norms).ravel()
    columns = np.linalg.norm(design,axis=0)
    solution,_,rank,sv = np.linalg.lstsq(design/columns,y,rcond=1e-11)
    full = null@(solution/columns)
    residual = op@full-target
    row = dict(component_norms=norms.tolist(),native_component_norms=native_norms.tolist(),n=n,lmax=lmax,scheme='frame_r4',free=null.shape[1],rank=int(rank),
               condition=float(sv[0]/sv[-1]),coefficients=full.tolist(),
               boundary_error=float(np.max(abs(constraints@full))),
               asymptotic_scale=float(field_row(2,0,0,n,list(range(0,lmax+1,2)))@full))
    for name,sl in (('test',slice(nt,nt+ne)),('corner',slice(nt+ne,None))):
        row[name+'_raw_max'] = float(np.max(abs(residual[sl])))
        row[name+'_frame_r4_max'] = float(np.max(abs(residual[sl]*scale[sl])))
    paths = [Path(__file__),PRIOR/'report.json',cache_path]+[ROOT/'scripts'/p for p in
             ('sgb_axis_chebyshev_fit.py','sgb_chebyshev_boundary_fit.py','sgb_kappa_coefficient_rows.py',
              'sgb_rotating_boundaries.py','sgb_rotating_asymptotic_fit.py','sgb_rotating_pilot.py',
              'sgb_rotating_fit_diagnostics.py','sgb_rotating_decay_weights.py','sgb_rotating_clustered.py')]
    if lmax!=26:
        paths.append(BASE/'weights.json')
    report = dict(rows=[row],change='Numeric component norms frozen to angular26, all other fitting rules and cache unchanged.',
                  decision='DIAGNOSTIC_ONLY; convergence and horizon regularity not established; no new physics',hashes=hashes(paths))
    if verify:
        compare(json.loads(OUT.read_text()),report)
        print('Fit replay passed',flush=True)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in row.items() if k!='coefficients'},indent=2),flush=True)

    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    reference_row = fit((26,args.verify))
    weights = dict(component_norms=reference_row['component_norms'],source='degree26 design norms before column equilibration',
                   hashes=hashes([Path(__file__),BASE/'degree-26.json']))
    weights_path = BASE/'weights.json'
    if args.verify:
        compare(json.loads(weights_path.read_text()),weights)
    else:
        weights_path.write_text(json.dumps(weights,indent=2)+'\n')
    with ProcessPoolExecutor(max_workers=2) as pool:
        other = list(pool.map(fit,[(n,args.verify) for n in (22,30)]))
    rows = [other[0],reference_row,other[1]]
    assert all(row['component_norms']==reference_row['component_norms'] for row in rows)
    reference = ROOT/'data/derived/sgb-axis-chebyshev-fit-v1/report.json'
    old = json.loads(reference.read_text())['rows'][0]
    compare(old,{key:rows[1][key] for key in old})
    paths = [Path(__file__),reference,weights_path]+[BASE/f'degree-{n}.json' for n in (22,26,30)]
    report = dict(rows=rows,degree26_reference_replay=True,hashes=hashes(paths),
                  scope='Numeric component weights frozen across angular22/26/30 at radial26; fit residuals uncorrected, analytic boundary corrections evaluated separately.')
    out = BASE/'report.json'
    if args.verify:
        compare(json.loads(out.read_text()),report)
        print('Sequence and reference replay passed',flush=True)
    else:
        out.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
