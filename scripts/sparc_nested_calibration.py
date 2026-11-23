"""Fixed factorial calibration of nested-sampling estimates on an analytic mixture."""
from concurrent.futures import ProcessPoolExecutor,as_completed
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import numpy as np
from scipy.stats import binomtest
from scripts.sparc_ddo154_nested import run


def coverage_interval(errors,limit):
    count = int(np.sum(np.abs(errors)<=limit))
    interval = binomtest(count,len(errors)).proportion_ci(method='wilson')
    return dict(count=count,total=len(errors),wilson95=[float(interval.low),float(interval.high)])


def main():
    root = Path(__file__).resolve().parents[1]
    for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(variable)=='1'
    prior = root/'data/derived/sparc-ddo154-nested-refinement-v1'
    snapshot = prior/'runner_before_calibration.py'
    original = json.loads((prior/'design.json').read_text())
    assert hashlib.sha256(snapshot.read_bytes()).hexdigest()==original['hashes']['scripts/sparc_ddo154_nested.py']
    out = root/'data/derived/sparc-nested-calibration-v1'
    out.mkdir(exist_ok=False)
    jobs = []
    for method in ('rslice','unif'):
        for nlive in (200,800):
            name = method+'-'+str(nlive)
            directory = out/name
            directory.mkdir()
            for seed in range(10101,10109):
                jobs.append((name,('control',seed,None,str(directory)),dict(sample=method,nlive=nlive,cap=150000)))
    paths = [snapshot,prior/'summary.json',Path(__file__),root/'scripts/sparc_ddo154_nested.py',
             root/'scripts/sparc_ddo154_impact.py',root/'docs/sparc_nested_calibration_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    workers = min(32,len(os.sched_getaffinity(0)))
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,workers=workers,
        jobs=[dict(configuration=n,seed=j[1],settings=s) for n,j,s in jobs],
        packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()}),indent=2)+'\n')
    results = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(run,j,s):(n,j[1]) for n,j,s in jobs}
        for future in as_completed(futures):
            name,seed = futures[future]
            try:
                result = future.result()
                result['configuration'] = name
                results.append(result)
            except Exception as error:
                failure = dict(configuration=name,seed=seed,error=repr(error))
                results.append(failure)
                (out/name/('failure-'+str(seed)+'.json')).write_text(json.dumps(failure,indent=2)+'\n')
    groups = []
    for name in sorted({j[0] for j in jobs}):
        rows = [r for r in results if r['configuration']==name]
        valid = [r for r in rows if 'error' not in r and np.isfinite(r['logz']) and r['logz_error']>0 and np.isfinite(r['logz_error'])]
        summary = dict(configuration=name,total=len(rows),finite_estimates=len(valid),
            numerical_gate_failures=sum(not r['run_gate'] for r in valid))
        if len(valid)==8:
            error = np.array([r['logz']-r['expected_logz'] for r in valid])
            reported = np.array([r['logz_error'] for r in valid])
            standardized = error/reported
            summary.update(mean_error=float(error.mean()),mean_error_se=float(error.std(ddof=1)/np.sqrt(8)),
                rms_error=float(np.sqrt(np.mean(error**2))),mean_reported_error=float(reported.mean()),
                standardized_mean=float(standardized.mean()),standardized_rms=float(np.sqrt(np.mean(standardized**2))),
                coverage1=coverage_interval(standardized,1),coverage2=coverage_interval(standardized,2),
                absolute_error_failures=int(np.sum(np.abs(error)>=.3)),
                mode_mass_failures=sum(abs(r['left_mass']-.3)>=.08 for r in valid),
                total_calls=sum(r['calls'] for r in valid),warnings=sum(len(r['warnings']) for r in valid))
        groups.append(summary)
    assert len(results)==32 and len({(r['configuration'],r['seed']) for r in results})==32
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    (out/'summary.json').write_text(json.dumps(dict(groups=groups,runs=results),indent=2)+'\n')
    print(json.dumps(groups,indent=2),flush=True)


if __name__=='__main__':
    main()
