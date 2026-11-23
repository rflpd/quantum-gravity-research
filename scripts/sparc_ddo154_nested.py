"""Two-seed nested-sampling crosscheck with analytic mixture control and fixed caps."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import time
import warnings
import numpy as np
from scipy.special import ndtri,logsumexp
from scipy.stats import norm
from scripts.sparc_ddo154_impact import model_terms


def prior_transform(unit):
    u = np.asarray(unit)
    return np.array([8+6*u[0],3*u[1],-.3+.2*ndtri(u[2]),-4+9*u[3],-2+5*u[4]])


def run(job, settings=None):
    name,seed,data,out = job
    import dynesty
    from dynesty.utils import quantile
    started = time.monotonic()
    control = name=='control'
    cap,nlive,ndim = (100000,200,1) if control else (200000,400,5)
    settings = settings or {}
    cap = settings.get('cap',cap)
    nlive = settings.get('nlive',nlive)
    target = settings.get('dlogz',.05)
    method = settings.get('sample','rwalk')
    if control:
        likelihood = lambda p:float(logsumexp([np.log(.3)+norm.logpdf(p[0],-3,.2),np.log(.7)+norm.logpdf(p[0],3,.5)]))
        transform = lambda u:20*u-10
    else:
        likelihood = lambda p:model_terms(p,data,name,True)['log_likelihood']
        transform = prior_transform
    options = {'walks':25} if method=='rwalk' else ({'slices':5} if method in ('rslice','slice') else {})
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        sampler = dynesty.NestedSampler(likelihood,transform,ndim,nlive=nlive,bound='multi',
            sample=method,rstate=np.random.default_rng(seed),**options)
        for _ in sampler.sample(maxcall=cap,dlogz=target):
            pass
        partial = sampler.results
        remaining = float(np.logaddexp(0,np.max(sampler.live_logl)+partial.logvol[-1]-partial.logz[-1]))
        for _ in sampler.add_live_points():
            pass
    result = sampler.results
    weights = np.exp(result.logwt-logsumexp(result.logwt))
    ess = float(1/(weights@weights))
    calls = int(np.sum(result.ncall))
    path = Path(out)/(name+'-'+str(seed)+'.npz')
    np.savez_compressed(path,samples=result.samples,logwt=result.logwt,logl=result.logl,
                        logz=result.logz,logzerr=result.logzerr,ncall=result.ncall,logvol=result.logvol)
    checked = remaining<target and calls<cap and result.logzerr[-1]<settings.get('max_logz_error',.25) and ess>=settings.get('min_ess',300 if control else 1000)
    summary = dict(name=name,seed=seed,remaining_logz_estimate=remaining,calls=calls,cap=cap,
        weight_ess=ess,logz=float(result.logz[-1]),logz_error=float(result.logzerr[-1]),
        settings=dict(nlive=nlive,sample=method,dlogz=target,cap=cap,**options),
        run_gate=bool(checked),elapsed_seconds=time.monotonic()-started,
        warnings=[str(w.message) for w in caught],sample_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        quantiles_16_50_84=[np.asarray(quantile(result.samples[:,i],[.16,.5,.84],weights=weights)).tolist() for i in range(ndim)])
    if control:
        summary.update(left_mass=float(weights[result.samples[:,0]<0].sum()),expected_logz=float(-np.log(20)))
        summary['control_gate'] = bool(checked and abs(summary['logz']+np.log(20))<.3 and abs(summary['left_mass']-.3)<.08)
    else:
        summary['upper_length_mass'] = float(weights[result.samples[:,4]>2.9].sum())
    (Path(out)/(name+'-'+str(seed)+'.json')).write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    print(json.dumps(summary),flush=True)
    return summary


def main():
    root = Path(__file__).resolve().parents[1]
    for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(var)=='1'
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    data = np.array(json.loads(identity.read_text())['data'])
    out = root/'data/derived/sparc-ddo154-nested-v2'
    out.mkdir(exist_ok=False)
    paths = [identity,Path(__file__),root/'scripts/sparc_ddo154_impact.py',
             root/'docs/sparc_ddo154_nested_protocol_20260925.md',
             root/'data/derived/sparc-ddo154-acceptance-v1/nfw-True.json']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,
        packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()},
        control_seeds=[10001,10002],real_seeds=[10011,10012],workers=6),indent=2)+'\n')
    with ProcessPoolExecutor(max_workers=2) as pool:
        controls = list(pool.map(run,[('control',s,data,str(out)) for s in (10001,10002)]))
    if not all(c['control_gate'] for c in controls):
        (out/'summary.json').write_text(json.dumps(dict(controls=controls,status='control_failed_no_real_runs'),indent=2)+'\n')
        return
    jobs = [(m,s,data,str(out)) for m in ('nfw','iso_literal','iso_density') for s in (10011,10012)]
    with ProcessPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(run,jobs))
    comparisons = []
    for model in ('nfw','iso_literal','iso_density'):
        a,b = [r for r in results if r['name']==model]
        qa,qb = np.array(a['quantiles_16_50_84']),np.array(b['quantiles_16_50_84'])
        widths = ((qa[:,2]-qa[:,0])+(qb[:,2]-qb[:,0]))/2
        median_gate = bool(np.all(np.abs(qa[:,1]-qb[:,1])<=.15*widths))
        logz_gate = abs(a['logz']-b['logz'])<=max(.5,3*np.hypot(a['logz_error'],b['logz_error']))
        upper_gate = abs(a['upper_length_mass']-b['upper_length_mass'])<.01
        check = dict(name=model,median_gate=median_gate,logz_repeatability=bool(logz_gate),upper_tail_gate=bool(upper_gate),
                     qualified=bool(a['run_gate'] and b['run_gate'] and median_gate and logz_gate and upper_gate))
        if model=='nfw':
            reference = json.loads(paths[-1].read_text())['posterior_quantiles_16_50_84']
            ref = np.array([reference[k] for k in ('log_mh','log_c','log_mld','log_amp','log_scl')])
            check['nuts_median_gate'] = bool(all(np.all(np.abs(q[:,1]-ref[:,1])<=.15*((q[:,2]-q[:,0])+(ref[:,2]-ref[:,0]))/2) for q in (qa,qb)))
            check['qualified'] = check['qualified'] and check['nuts_median_gate']
        comparisons.append(check)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    (out/'summary.json').write_text(json.dumps(dict(controls=controls,runs=results,comparisons=comparisons),indent=2)+'\n')
    print(json.dumps(comparisons),flush=True)


if __name__=='__main__':
    main()
