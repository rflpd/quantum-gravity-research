"""Bounded adaptive disk/bulge integration control, before real-data expansion."""
import hashlib
import json
from pathlib import Path
import numpy as np
import scipy
from scipy.integrate import cubature
from scipy.optimize import minimize
from scipy.special import roots_hermitenorm
from scipy.stats import norm
from astropy import units as u
from scripts.sparc_amplitude_quadrature import amplitude_statistics, integrate_order
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior


def log_cubature(function, limit=32., rtol=1e-5, cap=128):
    starts=[np.zeros(2),np.array([2.,-2.]),np.array([-2.,2.])]
    fits=[minimize(lambda x:-float(function(x[None,:])[0]),x,method='L-BFGS-B',
                   bounds=[(-limit,limit)]*2) for x in starts]
    best=min(fits,key=lambda f:f.fun)
    scale=-float(best.fun)
    if not np.isfinite(scale):
        raise ValueError('No finite scaling point')
    evaluations=0

    def scaled(z):
        nonlocal evaluations
        evaluations+=len(z)
        if evaluations>250000:
            raise ValueError('Evaluation budget exceeded')
        return np.exp(function(z)-scale)

    points=[np.clip(best.x+offset,-limit+1e-6,limit-1e-6) for offset in (-.5,0.,.5)]
    result=cubature(scaled,[-limit]*2,[limit]*2,rule='gk15',rtol=rtol,atol=0.,
                    max_subdivisions=cap,points=points,workers=1)
    if result.estimate<=0 or not np.isfinite(result.estimate):
        raise ValueError('Invalid cubature estimate')
    return dict(log_integral=float(np.log(result.estimate)+scale),status=result.status,
                estimated_relative_error=float(result.error/result.estimate),
                subdivisions=result.subdivisions,evaluations=evaluations,limit=limit,
                scaling_point=best.x.tolist(),optimizer_success=[bool(f.success) for f in fits])


def log_joint(data,meta,amplitude_order,angle_order):
    prior=PhysicalAnglePrior(meta,angle_order)
    az,aw=roots_hermitenorm(amplitude_order)
    aw=aw/np.sqrt(2*np.pi)
    c=data[:,3:6]*np.abs(data[:,3:6])

    def evaluate(z):
        result=np.full(len(z),-np.inf)
        for start in range(0,len(z),256):
            p=z[start:start+256]
            numerator=c[None,:,0]+.5*10**(.1*p[:,0,None])*c[None,:,1]+.7*10**(.1*p[:,1,None])*c[None,:,2]
            valid=(numerator>0).all(axis=1)
            if not valid.any():
                continue
            g=numerator[valid]/data[None,:,0]*((u.km/u.s)**2/u.kpc).to(u.m/u.s**2)
            total=g/(-np.expm1(-np.sqrt(g/1.2e-10)))
            shape=np.sqrt(total*data[None,:,0]*u.kpc.to(u.m))/1000
            center,precision,peak=amplitude_statistics(shape,data[:,1],data[:,2])
            expectation=prior.density(center[:,None]+az/np.sqrt(precision[:,None]))@aw
            with np.errstate(divide='ignore'):
                result[start+np.flatnonzero(valid)]=(norm.logpdf(p[valid]).sum(axis=1)+peak
                    +.5*np.log(2*np.pi/precision)+np.log(expectation))
        return result
    return evaluate


def main():
    root=Path(__file__).resolve().parents[1]
    source=root/'data/derived/sparc-synthetic-validation-v1/results.json'
    case=json.loads(source.read_text())['cases'][0]
    data,meta=np.array(case['data']),case['metadata']
    # The saved control has positive gas, disk and bulge, hence domain mass one.
    assert np.all(data[:,3:6]>0)
    runs=[]
    for orders in ((32,128),(64,256)):
        result=log_cubature(log_joint(data,meta,*orders))
        log_upper=-.5*float(np.sum(np.log(2*np.pi*data[:,2]**2)))
        result['log_relative_tail_bound']=float(log_upper+np.log(4.)+norm.logsf(32)-result['log_integral'])
        result['inner_orders']=list(orders)
        runs.append(result)
    reference=integrate_order(data,meta,128,64,256,prior_factory=PhysicalAnglePrior)
    difference=abs(runs[-1]['log_integral']-reference['log_integral'])
    refinement=abs(runs[-1]['log_integral']-runs[0]['log_integral'])
    passed=bool(all(r['status']=='converged' for r in runs) and max(difference,refinement)<.01
                and runs[-1]['estimated_relative_error']<1e-4
                and runs[-1]['log_relative_tail_bound']<np.log(1e-6))
    out=root/'data/derived/sparc-two-stellar-control-v1'
    out.mkdir(exist_ok=False)
    result=dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),seed=case['seed'],
                scipy_version=scipy.__version__,runs=runs,reference=reference,
                difference=difference,refinement=refinement,passed=passed,
                scope='Synthetic positive-force-domain control only; not real bulge-galaxy qualification')
    (out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
