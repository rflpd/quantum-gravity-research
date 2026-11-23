"""Finite prior-respecting displacements along the literal large-core ridge."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import brentq
from scripts.sparc_ddo154_geometry import core_functions
from scripts.sparc_ddo154_impact import model_terms


def combination(logmass, logc):
    f, _ = core_functions(10**logc)
    return float(logmass/3+2*logc-np.log10(f))


def allowed_mass_interval(target):
    offset0 = combination(0.,0.)
    offset3 = combination(0.,3.)
    return [max(8.,3*(target-offset3)),min(14.,3*(target-offset0))]


def solve_logc(target, logmass):
    if not 8 <= logmass <= 14:
        return None
    func = lambda c:combination(logmass,c)-target
    if func(0.)*func(3.) > 0:
        return None
    return float(brentq(func,0.,3.,xtol=1e-13))


def separation(delta, covariance):
    whitened = solve_triangular(np.linalg.cholesky(covariance),delta,lower=True)
    return float(whitened@whitened)


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/sparc-ddo154-geometry-v1/results.json'
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    states = [s for s in json.loads(source.read_text())['states'] if s['name']=='iso_literal' and s['xmax']<.2]
    assert len(states)==4
    data = np.array(json.loads(identity.read_text())['data'])
    paths = [source,identity,Path(__file__),root/'scripts/sparc_ddo154_geometry.py',
             root/'scripts/sparc_ddo154_impact.py',root/'docs/sparc_ddo154_ridge_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/sparc-ddo154-ridge-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,steps=[-.5,-.25,.25,.5],
        selected=[dict(seed=s['seed'],row=s['row']) for s in states]),indent=2)+'\n')
    results = []
    for s in states:
        theta = np.array(s['parameters'])
        target = combination(theta[0],theta[1])
        original = model_terms(theta,data,'iso_literal',True)
        mean = np.array(original['mean'])
        diagonal = np.diag(data[:,2]**2)
        delta_r = (data[:,0,None]-data[None,:,0])/10**theta[4]
        cov = diagonal+10**theta[3]*np.exp(-.5*delta_r**2)
        record = dict(seed=s['seed'],row=s['row'],parameters=theta.tolist(),xmax=s['xmax'],
            combination=target,allowed_logmass_interval=allowed_mass_interval(target),mean=mean.tolist(),steps=[])
        for step in (-.5,-.25,.25,.5):
            logmass = theta[0]+step
            c = solve_logc(target,logmass)
            trial = dict(step=step,new_logmass=float(logmass))
            if c is None:
                trial['status']='prior_boundary_stop'
            else:
                new = theta.copy()
                new[:2]=[logmass,c]
                terms = model_terms(new,data,'iso_literal',True)
                shifted = np.array(terms['mean'])
                delta = shifted-mean
                error = abs(combination(logmass,c)-target)
                assert error<1e-10
                trial.update(status='evaluated',parameters=new.tolist(),combination_error=error,
                    mean=shifted.tolist(),max_speed_change=float(np.max(np.abs(delta))),
                    max_relative_speed_change=float(np.max(np.abs(delta/mean))),
                    fixed_gp_curve_distance_squared=separation(delta,cov),
                    diagonal_curve_distance_squared=separation(delta,diagonal),
                    loglikelihood_change=terms['log_likelihood']-original['log_likelihood'])
            record['steps'].append(trial)
        results.append(record)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    summary = dict(states=len(results),evaluated=sum(t['status']=='evaluated' for r in results for t in r['steps']),
                   boundary_stops=sum(t['status']=='prior_boundary_stop' for r in results for t in r['steps']))
    (out/'results.json').write_text(json.dumps(dict(summary=summary,states=results),indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(summary=summary,states=[dict(seed=r['seed'],row=r['row'],
        allowed=r['allowed_logmass_interval'],steps=[{k:v for k,v in t.items() if k not in ('mean','parameters')} for t in r['steps']]) for r in results])))


if __name__=='__main__':
    main()
