"""Conditional fixed-RAR nuisance integration; no anomaly interpretation."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import io
import json
from pathlib import Path
import resource
import time
import zipfile

import numpy as np
from astropy import units as u
from astropy.table import Table
from scipy.special import logsumexp
from scipy.stats import norm, qmc, truncnorm


def log_likelihood(data, parameters, reference_inclination):
    """Columns are distance ratio, inclination (deg), disk M/L, bulge M/L."""
    p = np.asarray(parameters)
    c = data[:, 3:6]*np.abs(data[:, 3:6])
    numerator = c[None, :, 0]+p[:, 2, None]*c[None, :, 1]+p[:, 3, None]*c[None, :, 2]
    gbar = numerator/data[None, :, 0]*((u.km/u.s)**2/u.kpc).to(u.m/u.s**2)
    valid = (gbar > 0).all(axis=1)
    result = np.full(len(p), -np.inf)
    g = gbar[valid]
    total = g/(-np.expm1(-np.sqrt(g/1.2e-10)))
    radius = data[None, :, 0]*p[valid, 0, None]*u.kpc.to(u.m)
    pred = np.sqrt(total*radius)/1000*np.sin(np.deg2rad(p[valid, 1, None]))/np.sin(np.deg2rad(reference_inclination))
    result[valid] = -.5*np.sum(((data[None, :, 1]-pred)/data[None, :, 2])**2
                             +np.log(2*np.pi*data[None, :, 2]**2), axis=1)
    return result, valid


def summarize(log_likes, valid):
    nvalid = int(np.sum(valid))
    if nvalid == 0 or not np.isfinite(log_likes[valid]).all():
        raise ValueError('Empty domain or nonfinite valid likelihood')
    total = logsumexp(log_likes)
    weights = np.exp(log_likes-total)
    return dict(log_integral=float(total-np.log(nvalid)),
                importance_ess=float(1/np.sum(weights**2)),
                valid_prior_fraction=nvalid/len(valid), draws=len(valid))


def integrate(job):
    started = time.monotonic()
    galaxy, data, meta = job
    bulge = bool(np.any(data[:, 5] != 0))
    runs = []
    for power in (14, 16):
        for seed in (7301, 7302, 7303):
            draws = qmc.Sobol(d=4 if bulge else 3, scramble=True, seed=seed).random_base2(power)
            draws = np.clip(draws, np.finfo(float).eps, 1-np.finfo(float).eps)
            p = np.empty((len(draws), 4))
            d, ed, inc, ei = meta
            p[:, 0] = truncnorm.ppf(draws[:, 0], -d/ed, np.inf, loc=d, scale=ed)/d
            p[:, 1] = truncnorm.ppf(draws[:, 1], -inc/ei, (90-inc)/ei, loc=inc, scale=ei)
            p[:, 2] = 10**(np.log10(.5)+.1*norm.ppf(draws[:, 2]))
            p[:, 3] = 10**(np.log10(.7)+.1*norm.ppf(draws[:, 3])) if bulge else .7
            chunks = [log_likelihood(data, p[start:start+2048], inc)
                      for start in range(0, len(p), 2048)]
            summary = summarize(np.concatenate([v[0] for v in chunks]),
                                np.concatenate([v[1] for v in chunks]))
            runs.append(dict(power=power, seed=seed, **summary))
    low, high = runs[:3], runs[3:]
    spread = float(np.ptp([r['log_integral'] for r in high]))
    refinement = max(abs(a['log_integral']-b['log_integral']) for a,b in zip(low,high))
    ess = min(r['importance_ess'] for r in high)
    return dict(galaxy=galaxy, points=len(data), dimensions=4 if bulge else 3,
                runs=runs, replicate_range=spread, maximum_refinement_change=refinement,
                minimum_high_ess=ess, numerical_gate=bool(spread < .1 and refinement < .1 and ess >= 100),
                elapsed_seconds=time.monotonic()-started,
                worker_peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root/'data/raw/sparc-source-gate-v1'
    receipts = json.loads((raw/'receipts.json').read_text())
    for record in receipts:
        assert hashlib.sha256((raw/record['name']).read_bytes()).hexdigest() == record['sha256']
    sample_path = root/'data/derived/sparc-local-sample-v1/sample.json'
    sample = json.loads(sample_path.read_text())
    members = sorted(sample['membership'], key=lambda r: hashlib.sha256(
        ('sparc-local-v1:'+r['galaxy']).encode('ascii')).hexdigest())[:5]
    names = ['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff',
             'SBeff','Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog = Table.read(raw/'SPARC_Lelli2016c.mrt', format='ascii.no_header',
                         data_start=98, names=names, guess=False)
    jobs = []
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for member in members:
            name = member['galaxy']
            data = np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            meta = catalog[catalog['Galaxy'] == name][0]
            metadata = [float(meta[k]) for k in ('D','e_D','Inc','e_Inc')]
            assert len(data) and all(v > 0 for v in metadata)
            jobs.append((name, data, metadata))
    out = root/'data/derived/sparc-nuisance-pilot-v1'
    out.mkdir(exist_ok=False)
    with ProcessPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(integrate, jobs))
    result = dict(sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),
                  inputs=receipts, workers=5, resolutions=[14,16], seeds=[7301,7302,7303],
                  prior_domain='Product priors conditioned on positive gbar at every retained radius',
                  numerical_gate_all=all(r['numerical_gate'] for r in results), galaxies=results)
    (out/'results.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    for r in results:
        print(json.dumps({k:v for k,v in r.items() if k != 'runs'}), flush=True)


if __name__ == '__main__':
    main()
