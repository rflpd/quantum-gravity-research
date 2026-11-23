"""Positive-force domain normalization and one bounded real bulge pilot."""
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from astropy.table import Table
from scipy.integrate import quad
from scipy.stats import norm
from scripts.sparc_two_stellar_control import log_joint, log_cubature


def disk_survival(zbulge, gas, disk, bulge):
    if np.any(disk<0) or np.any(bulge<0):
        raise ValueError('Negative stellar force coefficient not supported')
    remainder=gas+.7*10**(.1*zbulge)*bulge
    if np.any((disk==0)&(remainder<=0)):
        return 0.
    positive=disk>0
    threshold=max(0.,float(np.max(-remainder[positive]/disk[positive]))) if positive.any() else 0.
    if threshold==0:
        return 1.
    return float(norm.sf(np.log10(threshold/.5)/.1))


def domain_mass(data):
    forces=data[:,3:6]*np.abs(data[:,3:6])
    gas,disk,bulge=forces.T
    value,error=quad(lambda z:norm.pdf(z)*disk_survival(z,gas,disk,bulge),-12.,12.,
                     epsabs=1e-10,epsrel=1e-10,limit=200)
    tail=2*norm.sf(12.)
    if value<=0:
        raise ValueError('Zero estimated valid prior mass')
    return dict(mass=float(value),estimated_absolute_error=float(error),
                outside_bulge_prior_mass_bound=float(tail),
                negative_gas_rows=int(np.sum(gas<0)),zero_disk_rows=int(np.sum(disk==0)))


def main():
    root=Path(__file__).resolve().parents[1]
    raw=root/'data/raw/sparc-source-gate-v1'
    receipts=json.loads((raw/'receipts.json').read_text())
    for r in receipts:
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest()==r['sha256']
    control_path=root/'data/derived/sparc-two-stellar-control-v1/results.json'
    assert json.loads(control_path.read_text())['passed']
    sample_path=root/'data/derived/sparc-local-sample-v1/sample.json'
    sample=json.loads(sample_path.read_text())
    names=['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff','SBeff',
           'Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog=Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    jobs={}
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for name in ('UGC02953','UGC05253','UGC09133'):
            member=next(r for r in sample['membership'] if r['galaxy']==name)
            data=np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            row=catalog[catalog['Galaxy']==name][0]
            meta=[float(row[k]) for k in ('D','e_D','Inc','e_Inc')]
            jobs[name]=(data,meta)
    out=root/'data/derived/sparc-bulge-pilot-v1'
    out.mkdir(exist_ok=False)
    domains={name:domain_mass(job[0]) for name,job in jobs.items()}
    result=dict(inputs=receipts,sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),
                control_sha256=hashlib.sha256(control_path.read_bytes()).hexdigest(),
                domains=domains,pilot='UGC02953',runs=[],passed=False)
    target=out/'results.json'
    target.write_text(json.dumps(result,indent=2)+'\n')
    data,meta=jobs[result['pilot']]
    mass=domains[result['pilot']]['mass']
    for orders in ((64,256),(128,512)):
        try:
            run=log_cubature(log_joint(data,meta,*orders),limit=48.)
            run['log_integral']-=np.log(mass)
            log_upper=-.5*float(np.sum(np.log(2*np.pi*data[:,2]**2)))
            run['log_relative_tail_bound']=float(log_upper+np.log(4.)+norm.logsf(48.)
                                                 -np.log(mass)-run['log_integral'])
            run['inner_orders']=list(orders)
        except Exception as error:
            run=dict(status='exception',error=repr(error),inner_orders=list(orders))
        result['runs'].append(run)
        target.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        print(json.dumps(run),flush=True)
        if run['status']!='converged':
            break
    if len(result['runs'])==2 and all(r['status']=='converged' for r in result['runs']):
        change=abs(result['runs'][1]['log_integral']-result['runs'][0]['log_integral'])
        result['refinement_change']=change
        result['passed']=bool(change<.01 and all(r['estimated_relative_error']<1e-4 and
                                 r['log_relative_tail_bound']<np.log(1e-6) for r in result['runs'])
                                 and domains[result['pilot']]['estimated_absolute_error']/mass<1e-6)
    target.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(domains=domains,passed=result['passed'])),flush=True)


if __name__=='__main__':
    main()
