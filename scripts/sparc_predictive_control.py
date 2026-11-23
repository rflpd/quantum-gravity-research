"""Synthetic-only posterior predictive shape calculation and small calibration."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from astropy import units as u
from scipy.special import roots_hermitenorm, logsumexp
from scipy.stats import chi2, norm, truncnorm
from scripts.sparc_two_stellar_control import log_joint
from scripts.sparc_forward_model import predict_velocity
from scripts.sparc_predictive_statistic import shape_discrepancy


def weighted_tail(logmass, logtail):
    denominator=float(logsumexp(logmass))
    numerator=float(logsumexp(logmass+logtail))
    if not np.isfinite(denominator) or not np.isfinite(numerator):
        raise ValueError('Nonfinite predictive integral')
    return dict(log_denominator=denominator,log_numerator=numerator,
                probability=float(np.exp(numerator-denominator)))


def prediction(data,meta,ml_order,amplitude_order,angle_order):
    if len(data)<2 or np.any(data[:,3:6]<=0):
        raise ValueError('This control requires positive gas/disk/bulge and >=2 radii')
    nodes,weights=roots_hermitenorm(ml_order)
    weights=weights/np.sqrt(2*np.pi)
    zd,zb=np.meshgrid(nodes,nodes,indexing='ij')
    wd,wb=np.meshgrid(weights,weights,indexing='ij')
    z=np.column_stack((zd.ravel(),zb.ravel()))
    logmass=log_joint(data,meta,amplitude_order,angle_order)(z)-norm.logpdf(z).sum(axis=1)
    with np.errstate(divide='ignore'):
        logmass+=np.log((wd*wb).ravel())
    components=data[:,3:6]*np.abs(data[:,3:6])
    logtail=[]
    for start in range(0,len(z),256):
        p=z[start:start+256]
        numerator=(components[None,:,0]+.5*10**(.1*p[:,0,None])*components[None,:,1]
                   +.7*10**(.1*p[:,1,None])*components[None,:,2])
        g=numerator/data[None,:,0]*((u.km/u.s)**2/u.kpc).to(u.m/u.s**2)
        total=g/(-np.expm1(-np.sqrt(g/1.2e-10)))
        shapes=np.sqrt(total*data[None,:,0]*u.kpc.to(u.m))/1000.
        discrepancy=shape_discrepancy(data[:,1],shapes,data[:,2])
        logtail.extend(chi2.logsf(discrepancy,len(data)-1).tolist())
    return dict(ml_order=ml_order,amplitude_order=amplitude_order,angle_order=angle_order,
                **weighted_tail(logmass,np.array(logtail)))


def evaluate(job):
    name,data,meta=job
    try:
        runs=[prediction(data,meta,*orders) for orders in ((32,32,128),(64,64,256))]
        deltas={key:abs(runs[1][key]-runs[0][key]) for key in
                ('log_denominator','log_numerator','probability')}
        passed=(max(deltas['log_denominator'],deltas['log_numerator'])<.01 and deltas['probability']<.001)
        return dict(name=name,runs=runs,deltas=deltas,passed=bool(passed),worker_pid=os.getpid())
    except Exception as error:
        return dict(name=name,error=repr(error),passed=False,worker_pid=os.getpid())


def main():
    root=Path(__file__).resolve().parents[1]
    for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(variable)=='1'
    source=root/'data/derived/sparc-synthetic-validation-v1/results.json'
    saved=json.loads(source.read_text())['cases']
    jobs=[('saved-'+str(c['seed']),np.array(c['data']),c['metadata']) for c in saved]
    generated=[]
    for seed in range(9500,9532):
        rng=np.random.default_rng(seed)
        data=np.array(saved[0]['data'])
        meta=saved[0]['metadata']
        d,ed,inc,ei=meta
        draw=rng.uniform(size=4)
        truth=dict(distance_ratio=float(truncnorm.ppf(draw[0],-d/ed,np.inf,loc=d,scale=ed)/d),
                   inclination_deg=float(truncnorm.ppf(draw[1],-inc/ei,(90-inc)/ei,loc=inc,scale=ei)),
                   reference_inclination_deg=inc,disk_ml=float(.5*10**(.1*norm.ppf(draw[2]))),
                   bulge_ml=float(.7*10**(.1*norm.ppf(draw[3]))))
        noiseless=predict_velocity(data,**truth)
        noise=rng.normal(size=len(data))*data[:,2]
        data[:,1]=noiseless+noise
        name='prior-'+str(seed)
        jobs.append((name,data,meta))
        generated.append(dict(name=name,seed=seed,truth=truth,metadata=meta,data=data.tolist(),
                              noiseless=noiseless.tolist(),noise=noise.tolist()))
    out=root/'data/derived/sparc-predictive-control-v1'
    out.mkdir(exist_ok=False)
    workers=min(32,len(os.sched_getaffinity(0)),len(jobs))
    (out/'design.json').write_text(json.dumps(dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        generated=generated,workers=workers,expected=[j[0] for j in jobs],
        selection='All six fixed synthetic radii; no observed-velocity cut reapplied',
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')
    results=[]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures={pool.submit(evaluate,job):job[0] for job in jobs}
        for future in as_completed(futures):
            result=future.result()
            assert result['name']==futures[future]
            results.append(result)
            (out/(result['name']+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
            print(json.dumps(dict(name=result['name'],passed=result['passed'],completed=len(results))),flush=True)
    prior_results=[r for r in results if r['name'].startswith('prior-')]
    summary=dict(total=len(results),passed=sum(r['passed'] for r in results),
                  prior_count=len(prior_results),prior_passed=sum(r['passed'] for r in prior_results),
                  calibration_summary_available=all(r['passed'] for r in prior_results))
    if summary['calibration_summary_available']:
        p=np.array([r['runs'][-1]['probability'] for r in prior_results])
        summary.update(mean=float(p.mean()),mean_standard_error=float(p.std(ddof=1)/np.sqrt(len(p))),
                       minimum=float(p.min()),maximum=float(p.max()),
                       below_005=int(np.sum(p<.05)),below_001=int(np.sum(p<.01)))
    summary['limits']='32 replicates only; conditional posterior predictive probabilities, not uniform p-values or rare-tail calibration'
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
