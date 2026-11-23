"""Bounded adaptive one-stellar-component integration with prior-tail bounds."""
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import roots_hermitenorm
from scipy.stats import norm
from astropy.table import Table
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior
from scripts.sparc_amplitude_quadrature import amplitude_statistics
from scripts.sparc_forward_model import predict_velocity


def adaptive_log_integral(function, low, high, tolerance=1e-9):
    grid = np.linspace(low,high,513)
    values = np.array([function(x) for x in grid])
    candidates = [i for i in range(1,len(grid)-1) if values[i]>=values[i-1] and values[i]>=values[i+1]
                  and np.isfinite(values[i])]
    peaks=[]
    for index in candidates:
        fit=minimize_scalar(lambda x:-function(x),bounds=(grid[index-1],grid[index+1]),method='bounded')
        peaks.append((float(fit.x),float(-fit.fun)))
    scale=max([float(values.max())]+[v for _,v in peaks])
    if not np.isfinite(scale):
        raise ValueError('No finite integrand')
    points=sorted(set([x for x,_ in peaks]+[float(grid[i]) for i in candidates]))
    integral,error=quad(lambda x:np.exp(function(x)-scale),low,high,
                        points=points,epsabs=tolerance,epsrel=tolerance,limit=400)
    if integral<=0:
        raise ValueError('Zero adaptive integral')
    return dict(log_integral=float(np.log(integral)+scale),estimated_relative_error=float(error/integral),
                located_peaks=[x for x,_ in peaks],integration_bounds=[low,high])


def stellar_integral(data,meta,limit,amplitude_order,angle_order):
    if np.any(data[:,5]!=0) or np.any(data[:,4]<0):
        raise ValueError('Pilot requires absent bulge and nonnegative disk contribution')
    gas=data[:,3]*np.abs(data[:,3])
    disk=data[:,4]**2
    if np.any((disk==0)&(gas<=0)):
        raise ValueError('No positive-force domain')
    threshold=max(0.,float(np.max(-gas[disk>0]/disk[disk>0])))
    domain_low=(np.log10(threshold/.5)/.1) if threshold>0 else -np.inf
    domain_logmass=float(norm.logsf(domain_low))
    low=max(-limit,domain_low+1e-10)
    prior=PhysicalAnglePrior(meta,angle_order)
    nodes,weights=roots_hermitenorm(amplitude_order)
    weights=weights/np.sqrt(2*np.pi)

    def logintegrand(z):
        if z<=domain_low:
            return -np.inf
        shape=predict_velocity(data,1.,meta[2],meta[2],disk_ml=.5*10**(.1*z))
        center,precision,peak=amplitude_statistics(shape,data[:,1],data[:,2])
        expectation=float(prior.density(center+nodes/np.sqrt(precision))@weights)
        if expectation<=0:
            return -np.inf
        return float(norm.logpdf(z)+peak+.5*np.log(2*np.pi/precision)+np.log(expectation))

    result=adaptive_log_integral(logintegrand,low,limit)
    result['log_integral']-=domain_logmass
    log_likelihood_upper=-.5*float(np.sum(np.log(2*np.pi*data[:,2]**2)))
    log_tail_prior=np.log(2.)+norm.logsf(limit)
    result.update(limit=limit,amplitude_order=amplitude_order,angle_order=angle_order,
                  domain_logmass=domain_logmass,
                  log_relative_tail_bound=float(log_likelihood_upper+log_tail_prior-domain_logmass-result['log_integral']))
    return result


def main():
    root=Path(__file__).resolve().parents[1]
    raw=root/'data/raw/sparc-source-gate-v1'
    receipts=json.loads((raw/'receipts.json').read_text())
    for r in receipts:
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest()==r['sha256']
    sample_path=root/'data/derived/sparc-local-sample-v1/sample.json'
    sample=json.loads(sample_path.read_text())
    names=['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff','SBeff',
           'Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog=Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    results=[]
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for name in ('NGC2403','UGC07089'):
            member=next(r for r in sample['membership'] if r['galaxy']==name)
            data=np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            row=catalog[catalog['Galaxy']==name][0]
            meta=[float(row[k]) for k in ('D','e_D','Inc','e_Inc')]
            runs=[stellar_integral(data,meta,*setting) for setting in ((24,64,256),(32,128,512))]
            change=abs(runs[1]['log_integral']-runs[0]['log_integral'])
            passed=bool(change<.01 and runs[-1]['estimated_relative_error']<1e-6
                        and runs[-1]['log_relative_tail_bound']<np.log(1e-6))
            results.append(dict(galaxy=name,runs=runs,refinement_change=change,passed=passed))
    out=root/'data/derived/sparc-adaptive-stellar-v1'
    out.mkdir(exist_ok=False)
    (out/'results.json').write_text(json.dumps(dict(inputs=receipts,
        sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),galaxies=results),indent=2,allow_nan=False)+'\n')
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
