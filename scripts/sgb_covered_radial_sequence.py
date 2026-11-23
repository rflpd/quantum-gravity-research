"""Radial22/26/30 control at angular30 with coefficient infinity constraints."""
import argparse
import hashlib
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import null_space

from sgb_axis_chebyshev_fit import boundary_matrix, PRIOR, ROOT
from sgb_kappa_coefficient_rows import coefficient_rows
from sgb_asymptotic_coefficient_rows import asymptotic_rows,check_reconstruction
from sgb_rotating_boundaries import field_row
from sgb_rotating_pilot import basis_jets
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

BASE = ROOT/'data/derived/sgb-covered-radial-sequence-v1'
PRIOR = ROOT/'data/derived/sgb-angular-density-cache-v1'
WEIGHTS = ROOT/'data/derived/sgb-fixed-weight-angular-v1/weights.json'
EXPANDED = ROOT/'data/derived/sgb-covered-radial-expansion-v1'


def hashes(paths):
    return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def fit(args):
    n,verify = args
    OUT = BASE/f'degree-{n}.json'
    previous = json.loads((PRIOR/'report.json').read_text())
    cache_path = PRIOR/'operators.npz'
    assert hashes([cache_path])[str(cache_path.relative_to(ROOT))] == previous['hashes'][str(cache_path.relative_to(ROOT))]
    cache = np.load(cache_path)
    a,lmax = .85,30
    reconstruction_error = check_reconstruction(a,n,lmax)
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
    norms = np.array(json.loads((WEIGHTS).read_text())['component_norms'])
    design = (mat/norms[None,:,None]).reshape(-1,null.shape[1])
    y = (rhs/norms).ravel()
    expansion_report = json.loads((EXPANDED/'report.json').read_text())
    expansion_path = EXPANDED/f'degree-{n}.npz'
    assert hashes([expansion_path])[str(expansion_path.relative_to(ROOT))] == expansion_report['hashes'][str(expansion_path.relative_to(ROOT))]
    extra = np.load(expansion_path)
    added_scale = frame_scale(extra['points'],4,rp)
    added_matrix = (extra['expanded']@null)*added_scale[:,:,None]/norms[None,:,None]
    added_y = extra['targets']*added_scale/norms
    design = np.concatenate((design,added_matrix.reshape(-1,null.shape[1])))
    y = np.concatenate((y,added_y.ravel()))
    columns = np.linalg.norm(design,axis=0)
    solution,_,rank,sv = np.linalg.lstsq(design/columns,y,rcond=1e-11)
    full = null@(solution/columns)
    residual = op@full-target
    row = dict(asymptotic_row_reconstruction_error=reconstruction_error,component_norms=norms.tolist(),native_component_norms=native_norms.tolist(),n=n,lmax=lmax,scheme='frame_r4',free=null.shape[1],rank=int(rank),
               condition=float(sv[0]/sv[-1]),coefficients=full.tolist(),
               boundary_error=float(np.max(abs(constraints@full))),
               asymptotic_scale=float(field_row(2,0,0,n,list(range(0,lmax+1,2)))@full))
    for name,sl in (('test',slice(nt,nt+ne)),('corner',slice(nt+ne,None))):
        row[name+'_raw_max'] = float(np.max(abs(residual[sl])))
        row[name+'_frame_r4_max'] = float(np.max(abs(residual[sl]*scale[sl])))
    paths = [Path(__file__),PRIOR/'report.json',cache_path]+[ROOT/'scripts'/p for p in
             ('sgb_asymptotic_coefficient_rows.py','sgb_axis_chebyshev_fit.py','sgb_chebyshev_boundary_fit.py','sgb_kappa_coefficient_rows.py',
              'sgb_rotating_boundaries.py','sgb_rotating_asymptotic_fit.py','sgb_rotating_pilot.py',
              'sgb_rotating_fit_diagnostics.py','sgb_rotating_decay_weights.py','sgb_rotating_clustered.py')]
    paths.extend([WEIGHTS,EXPANDED/'report.json',expansion_path])
    report = dict(rows=[row],change='Only radial degree varies22/26/30 at angular30; same old density36 cache plus261 fixed HP added rows, coefficient infinity rows and frozen numeric norms.',
                  decision='DIAGNOSTIC_ONLY; convergence and horizon regularity not established; no new physics',hashes=hashes(paths))
    if verify:
        try:
            compare(json.loads(OUT.read_text()),report)
            error = None
        except AssertionError as exc:
            error = str(exc)
        replay = dict(passed=error is None, first_failure=error, observed=report)
        replay_path = BASE/f'replay-degree-{n}.json'
        with replay_path.open('x') as handle:
            handle.write(json.dumps(replay,indent=2)+'\n')
        print('Fit replay '+('passed' if error is None else 'FAILED: '+error),flush=True)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in row.items() if k!='coefficients'},indent=2),flush=True)

    return row



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    degrees = (22,26,30)
    with ProcessPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(fit,[(ell,args.verify) for ell in degrees]))
    assert all(row['component_norms']==rows[0]['component_norms'] for row in rows)
    reference = ROOT/'data/derived/sgb-axis-layers-v1/hp/report.json'
    try:
        reference_row = json.loads(reference.read_text())['rows'][0]
        keys = [key for key in reference_row if key!='arm']
        compare({key:reference_row[key] for key in keys},{key:rows[1][key] for key in keys})
        reference_failure = None
    except AssertionError as exc:
        reference_failure = str(exc)
    paths = [Path(__file__),reference,WEIGHTS]+[BASE/f'degree-{ell}.json' for ell in degrees]
    report = dict(rows=rows,degree26_reference_replay=reference_failure is None,reference_failure=reference_failure,hashes=hashes(paths),
                  scope='Radial22/26/30 at angular30, fixed numeric weights and density36 cache plus261 frozen HP added points; corrected holdouts evaluated separately.')
    out = BASE/'report.json'
    if args.verify:
        try:
            compare(json.loads(out.read_text()),report)
            error = None
        except AssertionError as exc:
            error = str(exc)
        passed = error is None and all(json.loads((BASE/f'replay-degree-{n}.json').read_text())['passed'] for n in degrees)
        with (BASE/'replay-audit.json').open('x') as handle:
            json.dump(dict(passed=passed,aggregate_first_failure=error,observed=report),handle,indent=2)
        print('Sequence replay '+('passed' if passed else 'FAILED; all outcomes retained'),flush=True)
        if not passed:
            raise SystemExit(1)
    else:
        out.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()


