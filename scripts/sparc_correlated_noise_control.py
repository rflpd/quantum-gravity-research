"""Paired predeclared noise-correlation stress under unchanged diagonal inference."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scripts.sparc_predictive_control import evaluate


def correlation_matrix(radius,rho):
    radius = np.asarray(radius,dtype=float)
    if (radius.ndim != 1 or not np.isfinite(radius).all() or np.any(radius<=0)
            or not 0 <= rho < 1):
        raise ValueError('Positive finite radii and 0 <= rho < 1 required')
    kernel = np.exp(-np.abs(np.log(radius[:,None]/radius[None,:]))/np.log(2.))
    return (1-rho)*np.eye(len(radius))+rho*kernel


def main():
    root = Path(__file__).resolve().parents[1]
    for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(variable)=='1'
    source = root/'data/derived/sparc-predictive-control-v1'
    original = json.loads((source/'design.json').read_text())['generated']
    out = root/'data/derived/sparc-correlated-noise-control-v1'
    out.mkdir(exist_ok=False)
    files = [source/'design.json',Path(__file__),
             root/'docs/sparc_correlated_noise_protocol_20260925.md',
             root/'scripts/sparc_predictive_control.py',
             root/'scripts/sparc_two_stellar_control.py',
             root/'scripts/sparc_amplitude_quadrature.py',
             root/'scripts/sparc_angle_prior_audit.py',
             root/'scripts/sparc_predictive_statistic.py']
    jobs,designs,baseline = [],[],{}
    for case in original:
        path = source/(case['name']+'.json')
        files.append(path)
        old = json.loads(path.read_text())
        assert old['passed']
        baseline[case['name']] = old['runs'][-1]['probability']
        data = np.array(case['data'])
        latent = np.array(case['noise'])/data[:,2]
        independent = np.array(case['noiseless'])+data[:,2]*(np.linalg.cholesky(correlation_matrix(data[:,0],0))@latent)
        assert np.allclose(independent,data[:,1],rtol=0,atol=1e-12)
        for rho in (.5,.9):
            covariance = correlation_matrix(data[:,0],rho)
            noise = data[:,2]*(np.linalg.cholesky(covariance)@latent)
            changed = data.copy()
            changed[:,1] = np.array(case['noiseless'])+noise
            name = case['name']+'-rho'+str(rho)
            jobs.append((name,changed,case['metadata']))
            designs.append(dict(name=name,original=case['name'],rho=rho,
                correlation=covariance.tolist(),latent_noise=latent.tolist(),
                noise=noise.tolist(),data=changed.tolist(),metadata=case['metadata']))
    workers = min(32,len(os.sched_getaffinity(0)),len(jobs))
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    (out/'design.json').write_text(json.dumps(dict(cases=designs,workers=workers,hashes=hashes),indent=2)+'\n')
    results = {}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(evaluate,job):job[0] for job in jobs}
        for future in as_completed(futures):
            result = future.result()
            assert result['name']==futures[future]
            results[result['name']] = result
            (out/(result['name']+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    assert set(results)=={j[0] for j in jobs}
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    branches = []
    for rho in (.5,.9):
        branch = [d for d in designs if d['rho']==rho]
        passed = all(results[d['name']]['passed'] for d in branch)
        summary = dict(rho=rho,count=len(branch),all_passed=passed)
        if passed:
            probabilities = np.array([results[d['name']]['runs'][-1]['probability'] for d in branch])
            changes = probabilities-np.array([baseline[d['original']] for d in branch])
            summary.update(mean=float(probabilities.mean()),minimum=float(probabilities.min()),
                maximum=float(probabilities.max()),below_005=int(sum(probabilities<.05)),
                below_001=int(sum(probabilities<.01)),paired_mean_change=float(changes.mean()),
                paired_standard_error=float(changes.std(ddof=1)/np.sqrt(len(changes))))
        branches.append(summary)
    summary = dict(total=len(results),passed=sum(r['passed'] for r in results.values()),branches=branches,
                   limits='Synthetic misspecification stress only; not inferred galaxy covariance or significance')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
