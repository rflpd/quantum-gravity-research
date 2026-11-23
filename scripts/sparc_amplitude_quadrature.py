"""Fixed-prior amplitude reduction of the conditional RAR likelihood."""
from concurrent.futures import ProcessPoolExecutor
import argparse
import hashlib
import io
import json
from pathlib import Path
import time
import zipfile

import numpy as np
from astropy import units as u
from astropy.table import Table
from scipy.special import logsumexp, roots_hermitenorm, roots_legendre
from scipy.stats import chi2, norm, truncnorm
from scripts.sparc_predictive_statistic import shape_discrepancy
from scripts.sparc_covariance import GaussianCovariance


class AmplitudePrior:
    def __init__(self, meta, order):
        self.d, self.ed, inc, ei = meta
        nodes, weights = roots_legendre(order)
        angles = truncnorm.ppf((nodes+1)/2, -inc/ei, (90-inc)/ei, loc=inc, scale=ei)
        self.squared = (np.sin(np.deg2rad(angles))/np.sin(np.deg2rad(inc)))**2
        self.weights = weights/2

    def density(self, amplitude):
        a = np.asarray(amplitude)
        flat = a.ravel()
        output = np.zeros(len(flat))
        for start in range(0, len(flat), 2048):
            x = flat[start:start+2048, None]
            distance = self.d*x*x/self.squared
            jacobian = 2*self.d*x/self.squared
            values = norm.pdf((distance-self.d)/self.ed)/self.ed/norm.cdf(self.d/self.ed)*jacobian
            output[start:start+len(x)] = np.where(x[:,0] > 0, values@self.weights, 0.)
        return output.reshape(a.shape)


def amplitude_statistics(shape, observed, error):
    precision = np.sum((shape/error)**2, axis=-1)
    center = np.sum(shape*observed/error**2, axis=-1)/precision
    residual = (observed-center[...,None]*shape)/error
    log_peak = -.5*np.sum(residual**2+np.log(2*np.pi*error**2), axis=-1)
    return center, precision, log_peak


def integrate_order(data, meta, ml_order, amplitude_order, inclination_order,
                    *, prior_factory=AmplitudePrior, predictive=False, covariance=None):
    if predictive and len(data) < 2:
        raise ValueError('Predictive shape statistic requires at least two radii')
    gaussian = None if covariance is None else GaussianCovariance(covariance)
    if gaussian is not None and gaussian.size != len(data):
        raise ValueError('Covariance must match selected radii')
    z, weights = roots_hermitenorm(ml_order)
    weights = weights/np.sqrt(2*np.pi)
    bulge = bool(np.any(data[:,5] != 0))
    if bulge:
        zd, zb = np.meshgrid(z,z,indexing='ij')
        wd, wb = np.meshgrid(weights,weights,indexing='ij')
        disks, bulges = .5*10**(.1*zd.ravel()), .7*10**(.1*zb.ravel())
        ml_weights = (wd*wb).ravel()
    else:
        disks, bulges, ml_weights = .5*10**(.1*z), np.full(len(z),.7), weights
    az, aw = roots_hermitenorm(amplitude_order)
    aw = aw/np.sqrt(2*np.pi)
    prior = prior_factory(meta,inclination_order)
    components = data[:,3:6]*np.abs(data[:,3:6])
    log_terms, tail_terms, valid_mass = [], [], 0.
    for start in range(0,len(disks),256):
        ds, bs = disks[start:start+256,None], bulges[start:start+256,None]
        numerator = components[None,:,0]+ds*components[None,:,1]+bs*components[None,:,2]
        valid = (numerator > 0).all(axis=1)
        w = ml_weights[start:start+len(ds)][valid]
        valid_mass += float(w.sum())
        if not valid.any():
            continue
        gbar = numerator[valid]/data[None,:,0]*((u.km/u.s)**2/u.kpc).to(u.m/u.s**2)
        total = gbar/(-np.expm1(-np.sqrt(gbar/1.2e-10)))
        shape = np.sqrt(total*data[None,:,0]*u.kpc.to(u.m))/1000
        if gaussian is None:
            center, precision, peak = amplitude_statistics(shape,data[:,1],data[:,2])
        else:
            center, precision, peak, discrepancy = gaussian.statistics(shape,data[:,1])
        a = center[:,None]+az/np.sqrt(precision[:,None])
        expectation = prior.density(a)@aw
        with np.errstate(divide='ignore'):
            terms = np.log(w)+peak+.5*np.log(2*np.pi/precision)+np.log(expectation)
        log_terms.extend(terms.tolist())
        if predictive:
            if gaussian is None:
                discrepancy = shape_discrepancy(data[:,1],shape,data[:,2])
            tail_terms.extend((terms+chi2.logsf(discrepancy,len(data)-1)).tolist())
    if valid_mass <= 0:
        raise ValueError('No positive-force prior mass resolved')
    result = float(logsumexp(log_terms)-np.log(valid_mass))
    if not np.isfinite(result):
        raise ValueError('Nonfinite quadrature result')
    output = dict(ml_order=ml_order, amplitude_order=amplitude_order,
                inclination_order=inclination_order, log_integral=result,
                valid_prior_mass=valid_mass)
    if predictive:
        numerator = float(logsumexp(tail_terms)-np.log(valid_mass))
        if not np.isfinite(numerator):
            raise ValueError('Nonfinite predictive numerator; tail needs separate treatment')
        output.update(log_numerator=numerator, probability=float(np.exp(numerator-result)))
    return output


def run(job):
    name,data,meta = job
    started = time.monotonic()
    runs = [integrate_order(data,meta,*orders) for orders in
            ((32,32,32),(64,48,64),(128,64,128))]
    changes = [abs(b['log_integral']-a['log_integral']) for a,b in zip(runs,runs[1:])]
    return dict(galaxy=name,runs=runs,successive_changes=changes,
                refinement_gate=bool(max(changes) < .1),
                elapsed_seconds=time.monotonic()-started)


def axis_check(job):
    name,data,meta = job
    started = time.monotonic()
    runs = [integrate_order(data,meta,*orders) for orders in
            ((128,64,128),(256,64,128),(128,128,128),(128,64,256))]
    changes = [abs(r['log_integral']-runs[0]['log_integral']) for r in runs[1:]]
    return dict(galaxy=name,runs=runs,axis_changes=changes,
                axis_names=['stellar_mass','amplitude','inclination'],
                refinement_gate=bool(max(changes) < .01),
                elapsed_seconds=time.monotonic()-started)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--axis-check', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    raw = root/'data/raw/sparc-source-gate-v1'
    receipts = json.loads((raw/'receipts.json').read_text())
    for r in receipts:
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest() == r['sha256']
    sample_path = root/'data/derived/sparc-local-sample-v1/sample.json'
    sample = json.loads(sample_path.read_text())
    names = ['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff',
             'SBeff','Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog = Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    jobs = []
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for name in ('UGC07089','IC4202','UGC05716'):
            member = next(r for r in sample['membership'] if r['galaxy']==name)
            data = np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            meta = catalog[catalog['Galaxy']==name][0]
            jobs.append((name,data,[float(meta[k]) for k in ('D','e_D','Inc','e_Inc')]))
    out = root/('data/derived/sparc-amplitude-axis-v1' if args.axis_check else
                'data/derived/sparc-amplitude-quadrature-v1')
    out.mkdir(exist_ok=False)
    with ProcessPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(axis_check if args.axis_check else run,jobs))
    (out/'results.json').write_text(json.dumps(dict(inputs=receipts,
        sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),
        galaxies=results),indent=2,allow_nan=False)+'\n')
    print(json.dumps(results,indent=2))


if __name__ == '__main__':
    main()
