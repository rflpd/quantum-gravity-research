"""Bounded MAP exploration of one preselected curve; not model evidence."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from astropy import constants as constants, units as u
from scipy.linalg import solve_triangular
from scipy.optimize import minimize
from scipy.stats import norm, qmc

G = constants.G.to_value(u.kpc*u.km**2/u.s**2/u.Msun)
H = .073


def halo_velocity(radius,logmass,logc,model):
    mass,c = 10**logmass,10**logc
    rvir = (G*mass/(100*H**2))**(1/3)
    x = c*np.asarray(radius)/rvir
    if model=='nfw':
        f = lambda t:np.log1p(t)-t/(1+t)
        ratio = rvir/np.asarray(radius)*f(x)/f(c)
    elif model in ('iso_literal','iso_density'):
        def f(t):
            t = np.asarray(t)
            return np.where(t<1e-3,t*t/3-t**4/5+t**6/7,1-np.arctan(t)/t)
        ratio = f(x)/f(c)
        if model=='iso_literal':
            ratio *= rvir/np.asarray(radius)
    else:
        raise ValueError('Unknown halo model')
    return np.sqrt(G*mass/rvir*ratio)


def model_terms(theta,data,model,gp):
    halo = halo_velocity(data[:,0],theta[0],theta[1],model)
    mean = np.sqrt(halo**2+data[:,3]**2+10**theta[2]*data[:,4]**2)
    covariance = np.diag(data[:,2]**2)
    if gp:
        delta = (data[:,0,None]-data[None,:,0])/10**theta[4]
        covariance += 10**theta[3]*np.exp(-.5*delta**2)
    factor = np.linalg.cholesky(covariance)
    residual = solve_triangular(factor,data[:,1]-mean,lower=True)
    chi2 = float(residual@residual)
    loglike = -.5*(chi2+len(data)*np.log(2*np.pi)+2*np.log(np.diag(factor)).sum())
    logprior = norm.logpdf(theta[2],-.3,.2)-np.log(6)-np.log(3)
    if gp:
        logprior -= np.log(9)+np.log(5)
    return dict(log_likelihood=float(loglike),log_prior=float(logprior),
                log_posterior=float(loglike+logprior),chi2=chi2,mean=mean.tolist())


def evaluate(job):
    model,gp,index,start,data = job
    bounds = [(8,14),(0,3),(-3,2)]+([(-4,5),(-2,3)] if gp else [])
    result = minimize(lambda t:-model_terms(t,data,model,gp)['log_posterior'],start,
        method='L-BFGS-B',bounds=bounds,
        options=dict(maxiter=2000,maxfun=20000,ftol=1e-12,gtol=1e-7))
    return dict(model=model,gp=gp,start_index=index,start=start.tolist(),
        success=bool(result.success),message=str(result.message),parameters=result.x.tolist(),
        iterations=int(result.nit),evaluations=int(result.nfev),worker_pid=os.getpid(),
        boundary_parameters=[i for i,(a,b) in enumerate(bounds) if min(result.x[i]-a,b-result.x[i])<1e-5],
        **model_terms(result.x,data,model,gp))


def main():
    root = Path(__file__).resolve().parents[1]
    for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(variable)=='1'
    identity_path = root/'data/raw/sparc-cds-identity-v1/identity.json'
    identity = json.loads(identity_path.read_text())
    assert identity['exact_match']
    data = np.array(identity['data'])
    assert np.all(data[:,3]>=0) and np.all(data[:,5]==0)
    jobs = []
    for model in ('nfw','iso_literal','iso_density'):
        for gp in (False,True):
            draws = qmc.Sobol(5 if gp else 3,scramble=True,seed=9701).random_base2(4)
            starts = draws.copy()
            starts[:,0] = 8+6*draws[:,0]
            starts[:,1] = 3*draws[:,1]
            starts[:,2] = norm.ppf(draws[:,2],loc=-.3,scale=.2)
            if gp:
                starts[:,3] = -4+9*draws[:,3]
                starts[:,4] = -2+5*draws[:,4]
            jobs.extend((model,gp,i,s,data) for i,s in enumerate(starts))
    out = root/'data/derived/sparc-ddo154-impact-v1'
    out.mkdir(exist_ok=False)
    paths = [identity_path,Path(__file__),root/'docs/sparc_ddo154_optimization_protocol_20260925.md',
             root/'data/raw/sparc-covariance-followup-v1/fit_nfw_iso.py']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    workers = min(32,len(os.sched_getaffinity(0)),len(jobs))
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,workers=workers,
        starts=[dict(model=m,gp=g,index=i,parameters=s.tolist()) for m,g,i,s,_ in jobs]),indent=2)+'\n')
    results = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for future in as_completed([pool.submit(evaluate,job) for job in jobs]):
            result = future.result()
            results.append(result)
            name = result['model']+'-'+str(result['gp'])+'-'+str(result['start_index'])
            (out/(name+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    summaries = []
    for model in ('nfw','iso_literal','iso_density'):
        for gp in (False,True):
            branch = [r for r in results if r['model']==model and r['gp']==gp]
            successful = [r for r in branch if r['success']]
            failed = [r for r in branch if not r['success']]
            best = max(successful,key=lambda r:r['log_posterior']) if successful else None
            near = sum(best['log_posterior']-r['log_posterior']<.001 for r in successful) if best else 0
            summaries.append(dict(model=model,gp=gp,successful=len(successful),best=best,
                best_failed=max(failed,key=lambda r:r['log_posterior']) if failed else None,
                near_best_count=near,repeatability_gate=near>=4))
    assert len(results)==96 and all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    (out/'summary.json').write_text(json.dumps(summaries,indent=2)+'\n')
    for r in summaries:
        print(json.dumps(dict(model=r['model'],gp=r['gp'],successful=r['successful'],near_best=r['near_best_count'],
            best={k:r['best'][k] for k in ('parameters','chi2','log_posterior','boundary_parameters')} if r['best'] else None)))


if __name__=='__main__':
    main()
