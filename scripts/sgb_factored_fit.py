"""Degree26 controlled refit in infinity/axis-factored coordinates."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import null_space
from sgb_factored_basis import basis_jets
from sgb_factored_map import constraints
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-factored-fit-v1'
OLD = ROOT/'data/derived/sgb-angular-density-cache-v1'
ADDED = ROOT/'data/derived/sgb-added-local-cache-v1'
WEIGHTS = ROOT/'data/derived/sgb-fixed-weight-angular-v1/weights.json'


def hashes(paths):
    return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def initialize():
    global POINTS,OPERATORS,TARGETS
    with np.load(ADDED/'local-operators.npz') as data:
        POINTS,OPERATORS,TARGETS = (data[k] for k in ('points','operators','targets'))


def expand(index):
    x,u = POINTS[index]
    p = 1+np.sqrt(1-.85**2)
    with mp.workdps(100):
        operator = mp.matrix([[mp.mpf(str(v)) for v in row] for row in OPERATORS[index]])
        basis = mp.matrix(basis_jets(x,u,26,30,p).tolist())
        matrix = np.array((operator*basis).tolist(),dtype=float)
        target = np.array([float(mp.mpf(str(v))) for v in TARGETS[index]])
    return matrix,target


def compute(verify):
    metadata = json.loads((OLD/'report.json').read_text())
    for folder in (OLD,ADDED):
        report = json.loads((folder/'report.json').read_text())
        filename = 'operators.npz' if folder==OLD else 'local-operators.npz'
        key = str((folder/filename).relative_to(ROOT))
        assert hashes([folder/filename])[key]==report['hashes'][key]
    if not verify:
        OUT.mkdir(parents=True,exist_ok=False)
        initialize()
        with ProcessPoolExecutor(max_workers=16,initializer=initialize) as pool:
            rows = []
            for index,row in enumerate(pool.map(expand,range(len(POINTS)))):
                rows.append(row)
                if (index+1)%30==0:
                    print(f'Expanded {index+1}/{len(POINTS)} added points',flush=True)
        np.savez_compressed(OUT/'added.npz',points=POINTS,expanded=np.array([r[0] for r in rows]),targets=np.array([r[1] for r in rows]))
    else:
        saved = json.loads((OUT/'report.json').read_text())
        key = str((OUT/'added.npz').relative_to(ROOT))
        assert hashes([OUT/'added.npz'])[key]==saved['hashes'][key]
    cache,extra = np.load(OLD/'operators.npz'),np.load(OUT/'added.npz')
    n,L,p = 26,30,1+np.sqrt(1-.85**2)
    _,boundary = constraints(.85,n,L)
    null = null_space(boundary,rcond=1e-11)
    assert null.shape[1]==1543
    local = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['operators']])
    expanded = np.array([m@basis_jets(x,u,n,L,p) for m,(x,u) in zip(local,cache['points'])])
    target = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets']])
    nt,ne = len(metadata['train']),len(metadata['test'])
    scale = frame_scale(cache['points'],4,p)
    extra_scale = frame_scale(extra['points'],4,p)
    norms = np.array(json.loads(WEIGHTS.read_text())['component_norms'])
    design = ((expanded[:nt]@null)*scale[:nt,:,None]/norms[None,:,None]).reshape(-1,null.shape[1])
    added = ((extra['expanded']@null)*extra_scale[:,:,None]/norms[None,:,None]).reshape(-1,null.shape[1])
    design = np.concatenate((design,added))
    y = np.concatenate(((target[:nt]*scale[:nt]/norms).ravel(),(extra['targets']*extra_scale/norms).ravel()))
    columns = np.linalg.norm(design,axis=0)
    print(f'Solving {design.shape}, fixed numeric weights',flush=True)
    solution,_,rank,sv = np.linalg.lstsq(design/columns,y,rcond=1e-11)
    parameters = null@(solution/columns)
    residual = expanded@parameters-target
    row = dict(n=n,lmax=L,parameters=parameters.tolist(),free=null.shape[1],rank=int(rank),condition=float(sv[0]/sv[-1]),component_norms=norms.tolist(),
               horizon_constraint_error=float(np.max(abs(boundary@parameters))),asymptotic_scale=float(parameters[0]))
    for name,sl in (('test',slice(nt,nt+ne)),('corner',slice(nt+ne,None))):
        row[name+'_frame_r4_max'] = float(np.max(abs(residual[sl]*scale[sl])))
    paths = [Path(__file__),OLD/'report.json',OLD/'operators.npz',ADDED/'report.json',ADDED/'local-operators.npz',WEIGHTS,OUT/'added.npz']
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_map','sgb_factored_infinity','sgb_kappa_coefficient_rows',
              'sgb_rotating_boundaries','sgb_spectral_precision_audit','sgb_rotating_fit_diagnostics','sgb_rotating_decay_weights','sgb_rotating_clustered')]
    return dict(rows=[row],hashes=hashes(paths),scope='Degree26,L30, same1728+261 points, same local operators and weights. Direct binary64 factored basis; added expansion100digits then double. No post-fit horizon corrections. Not convergence or qualified metric.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute(args.verify)
    if args.verify:
        try:
            compare(json.loads((OUT/'report.json').read_text()),report)
            failure = None
        except AssertionError as exc:
            failure = str(exc)
        with (OUT/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=failure is None,failure=failure,observed=report),indent=2)+'\n')
        print('Replay '+('passed' if failure is None else 'FAILED: '+failure),flush=True)
        if failure is not None:
            raise SystemExit(1)
    else:
        with (OUT/'report.json').open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report['rows'][0].items() if k!='parameters'},indent=2))


if __name__=='__main__':
    main()
