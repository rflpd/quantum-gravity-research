"""Bounded defensive-mixture repair of the conditional SPARC pilot."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from astropy.table import Table
from scipy.optimize import minimize
from scipy.special import logsumexp
from scipy.stats import norm, multivariate_normal, qmc, truncnorm
from scripts.sparc_nuisance_pilot import log_likelihood


def mixture_draws(prior, mean, covariance, power, seed):
    dim = len(mean)
    uniform = qmc.Sobol(dim+1, scramble=True, seed=seed).random_base2(power)
    uniform = np.clip(uniform, np.finfo(float).eps, 1-np.finfo(float).eps)
    broad = uniform[:, 0] < .2
    values = mean+norm.ppf(uniform[:, 1:])@np.linalg.cholesky(covariance).T
    values[broad] = prior.ppf(uniform[broad, 1:])
    logprior = prior.logpdf(values)
    logproposal = np.logaddexp(np.log(.2)+logprior,
                               np.log(.8)+multivariate_normal.logpdf(values, mean, covariance))
    return values, logprior-logproposal


def estimate(loglikelihood, logratio, valid):
    numerator = loglikelihood+logratio
    denominator = np.where(valid, logratio, -np.inf)
    ln, ld = logsumexp(numerator), logsumexp(denominator)
    if not np.isfinite(ln) or not np.isfinite(ld):
        raise ValueError('No finite mass')
    weight = np.exp(numerator-ln)
    return dict(log_integral=float(ln-ld), importance_ess=float(1/np.sum(weight**2)),
                domain_mass_estimate=float(np.exp(ld-np.log(len(valid)))))


def hessian(function, point, step=.001):
    eye = np.eye(len(point))*step
    result = np.empty((len(point), len(point)))
    center = function(point)
    for i in range(len(point)):
        result[i, i] = (function(point+eye[i])-2*center+function(point-eye[i]))/step**2
        for j in range(i):
            value = (function(point+eye[i]+eye[j])-function(point+eye[i]-eye[j])
                     -function(point-eye[i]+eye[j])+function(point-eye[i]-eye[j]))/(4*step**2)
            result[i,j] = result[j,i] = value
    return result


class Prior:
    def __init__(self, meta, bulge):
        self.meta = meta
        self.dim = 4 if bulge else 3
        d, ed, inc, ei = meta
        self.bounds = [(-d/ed, np.inf), (-inc/ei, (90-inc)/ei)]

    def ppf(self, uniform):
        z = norm.ppf(uniform)
        for index, (low, high) in enumerate(self.bounds):
            z[:,index] = truncnorm.ppf(uniform[:,index], low, high)
        return z

    def logpdf(self, z):
        value = norm.logpdf(z[:,2:]).sum(axis=1)
        for index, (low, high) in enumerate(self.bounds):
            value += truncnorm.logpdf(z[:,index], low, high)
        return value

    def physical(self, z):
        d, ed, inc, ei = self.meta
        return np.column_stack(((d+ed*z[:,0])/d, inc+ei*z[:,1],
                                .5*10**(.1*z[:,2]),
                                .7*10**(.1*z[:,3]) if self.dim == 4 else np.full(len(z),.7)))


def repair(job):
    name, data, meta = job
    prior = Prior(meta, bool(np.any(data[:,5] != 0)))

    def likelihood(z):
        good = np.isfinite(prior.logpdf(z))
        result, valid = np.full(len(z), -np.inf), np.zeros(len(z), bool)
        if good.any():
            result[good], valid[good] = log_likelihood(data, prior.physical(z[good]), meta[2])
        return result, valid

    def objective(z):
        ll, _ = likelihood(z[None,:])
        value = -(ll[0]+prior.logpdf(z[None,:])[0])
        return float(value) if np.isfinite(value) else 1e100

    starts = prior.ppf(qmc.Sobol(prior.dim, scramble=True, seed=8101).random_base2(9))
    scores = np.array([objective(z) for z in starts])
    starts = [np.zeros(prior.dim), *starts[np.argsort(scores)[:2]]]
    bounds = [(lo+1e-6, hi-1e-6) for lo,hi in prior.bounds]+[(None,None)]*(prior.dim-2)
    fits = [minimize(objective, z, method='L-BFGS-B', bounds=bounds,
                     options={'maxiter':1000, 'ftol':1e-12}) for z in starts]
    best = min(fits, key=lambda fit: fit.fun)
    curvature = hessian(objective, best.x)
    eigenvalues = np.linalg.eigvalsh(curvature)
    if eigenvalues.min() <= 0 or not np.isfinite(curvature).all():
        return dict(galaxy=name, numerical_gate=False, failure='Unusable proposal curvature',
                    proposal_mean=best.x.tolist(), curvature_eigenvalues=eigenvalues.tolist(),
                    optimizer_success=[bool(f.success) for f in fits],
                    optimizer_objectives=[float(f.fun) for f in fits])
    covariance = 2*np.linalg.inv(curvature)
    runs = []
    for power in (14,16):
        for seed in (8201,8202,8203):
            z, ratio = mixture_draws(prior, best.x, covariance, power, seed)
            parts = [likelihood(z[start:start+2048]) for start in range(0,len(z),2048)]
            result = estimate(np.concatenate([r[0] for r in parts]), ratio,
                              np.concatenate([r[1] for r in parts]))
            runs.append(dict(power=power, seed=seed, **result))
    spread = float(np.ptp([r['log_integral'] for r in runs[3:]]))
    refinement = max(abs(a['log_integral']-b['log_integral']) for a,b in zip(runs[:3],runs[3:]))
    ess = min(r['importance_ess'] for r in runs[3:])
    return dict(galaxy=name, proposal_mean=best.x.tolist(), proposal_covariance=covariance.tolist(),
                optimizer_success=[bool(f.success) for f in fits],
                optimizer_objectives=[float(f.fun) for f in fits],
                curvature_eigenvalues=eigenvalues.tolist(), runs=runs,
                replicate_range=spread, maximum_refinement_change=refinement,
                minimum_high_ess=ess, numerical_gate=bool(spread<.1 and refinement<.1 and ess>=100))


def main():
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
    out = root/'data/derived/sparc-importance-repair-v1'
    out.mkdir(exist_ok=True)
    if (out/'results.json').exists():
        raise FileExistsError('Refusing to overwrite results')
    with ProcessPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(repair,jobs))
    result = dict(inputs=receipts, sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),
                  mixture_prior_fraction=.2, covariance_inflation=2., galaxies=results)
    (out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    for r in results:
        print(json.dumps({k:v for k,v in r.items() if k not in ('proposal_covariance','runs')},indent=2))


if __name__ == '__main__':
    main()
