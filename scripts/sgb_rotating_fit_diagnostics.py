"""Controlled solver diagnostics, not qualified rotating spacetime solutions."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

from sgb_rotating_pilot import OUT as PILOT, basis_jets, local_maps
from sgb_rotating_boundaries import boundary_matrix

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-rotating-fit-diagnostics-v1/report.json'
COMPONENTS = ((0,0),(0,3),(1,1),(2,2),(1,2),(2,1),(3,3),(3,0))
NAMES = ('tt','tphi','rr','uu','ru','ur','phiphi','phit')


def kappa_row(a, u, n, lmax, kfun):
    rp = 1+np.sqrt(1-a*a)
    jets = basis_jets(1, u, n, lmax, rp).reshape(4,6,-1)
    k, kp = kfun(a, rp, u)
    n1 = -jets[0,1]+kp*(2*jets[1,0]-jets[3,0])+k*(2*jets[1,1]-jets[3,1])
    n0 = (rp*rp+a*a*u*u)*2*(rp-1)/(4*rp*rp)
    return (rp-1)/(4*rp)*(n1/n0-jets[2,0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    pilot = json.loads((PILOT/'report.json').read_text())
    cache_path = PILOT/'operators.npz'
    assert hashlib.sha256(cache_path.read_bytes()).hexdigest() == pilot['cache_sha256']
    cache = np.load(cache_path)
    a = pilot['a']
    rp = 1+np.sqrt(1-a*a)
    _, kfun = local_maps()
    points = pilot['train']+pilot['test']
    nt = len(pilot['train'])
    target = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets']])
    subsets = {'original': (0,1,2,3), 'with_ru': (0,1,2,3,4),
               'all_nonzero': tuple(range(8))}
    rows = []
    for n,lmax in ((4,4),(6,6)):
        base = boundary_matrix(a,n,lmax)
        operators = np.array([cache['operators'][i]@basis_jets(x,u,n,lmax,rp)
                              for i,(x,u) in enumerate(points)])
        op = np.array([[m[b,c] for b,c in COMPONENTS] for m in operators])
        kr = np.array([kappa_row(a,u,n,lmax,kfun) for u in np.linspace(-.98,.98,31)])
        ref = kappa_row(a,0,n,lmax,kfun)
        extra = np.array([kappa_row(a,u,n,lmax,kfun)-ref
                          for u in np.linspace(.03,.99,2*lmax+7)])
        extra /= np.linalg.norm(extra,axis=1)[:,None]
        for impose_kappa in (False,True):
            constraints = np.vstack((base,extra)) if impose_kappa else base
            null = null_space(constraints,rcond=1e-11)
            reduced = op@null
            for name, subset in subsets.items():
                for weighting in ('row_norm','component_rms'):
                    mat = reduced[:nt,subset,:]
                    rhs = target[:nt,subset]
                    norms = np.linalg.norm(mat,axis=2)
                    if weighting == 'component_rms':
                        norms = np.broadcast_to(np.sqrt(np.mean(norms**2,axis=0)),norms.shape)
                    assert np.min(norms)>0
                    fit = (mat/norms[:,:,None]).reshape(-1,null.shape[1])
                    y = (rhs/norms).ravel()
                    sol,_,rank,sv = np.linalg.lstsq(fit,y,rcond=1e-11)
                    full = null@sol
                    residual = op@full-target
                    test = residual[nt:]
                    per_component = np.max(abs(test),axis=0)
                    rows.append(dict(n=n,lmax=lmax,kappa_constrained=impose_kappa,
                        subset=name,weighting=weighting,free=null.shape[1],rank=int(rank),
                        condition=float(sv[0]/sv[-1]),
                        scaled_training_rms=float(np.sqrt(np.mean((fit@sol-y)**2))),
                        train_max=float(np.max(abs(residual[:nt]))),
                        test_max=float(np.max(abs(test))),
                        test_component_max=dict(zip(NAMES,map(float,per_component))),
                        test_component_scaled_max=dict(zip(NAMES,map(float,
                            np.max(abs(test)/(1+abs(target[nt:])),axis=0)))),
                        kappa_peak_to_peak=float(np.ptp(kr@full)),
                        boundary_error=float(np.max(abs(base@full))),
                        coefficients=full.tolist()))
    # The original two fits are regression controls, not newly selected winners.
    for old in pilot['rows']:
        row = next(r for r in rows if r['n']==old['n'] and not r['kappa_constrained']
                   and r['subset']=='original' and r['weighting']=='row_norm')
        assert np.isclose(row['test_max'],old['offgrid_max'],rtol=1e-8,atol=1e-10)
        assert np.allclose(row['coefficients'],old['coefficients'],rtol=1e-7,atol=1e-9)
    paths = [Path(__file__),PILOT/'report.json',cache_path,
             ROOT/'scripts/sgb_rotating_pilot.py',ROOT/'scripts/sgb_rotating_boundaries.py']
    report = dict(rows=rows,hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                                  for p in paths},
        decision='DIAGNOSTIC_ONLY: reused test points, no independent convergence or physical qualification',
        caveat='All-component fitting has no withheld component; off-grid tests remain. Mixed components have coordinate-dependent scales. Kappa formula is inherited, not independently derived here.')
    if args.verify:
        assert json.loads(OUT.read_text())==report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in row.items() if k not in
        ('coefficients','test_component_max','test_component_scaled_max')} for row in rows],indent=2))


if __name__=='__main__':
    main()
