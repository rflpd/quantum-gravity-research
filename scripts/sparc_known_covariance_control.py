"""Recovery on frozen correlated synthetic data with supplied true covariance."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scripts.sparc_amplitude_quadrature import integrate_order
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior


def evaluate(case):
    try:
        data = np.array(case['data'])
        covariance = data[:,2,None]*np.array(case['correlation'])*data[None,:,2]
        runs = [integrate_order(data,case['metadata'],*orders,
                prior_factory=PhysicalAnglePrior,predictive=True,covariance=covariance)
                for orders in ((32,32,128),(64,64,256))]
        changes = {key:abs(runs[1][key]-runs[0][key])
                   for key in ('log_integral','log_numerator','probability')}
        passed = max(changes['log_integral'],changes['log_numerator'])<.01 and changes['probability']<.001
        return dict(name=case['name'],runs=runs,changes=changes,passed=bool(passed),worker_pid=os.getpid())
    except Exception as error:
        return dict(name=case['name'],passed=False,error=repr(error),worker_pid=os.getpid())


def main():
    root = Path(__file__).resolve().parents[1]
    for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(variable)=='1'
    source = root/'data/derived/sparc-correlated-noise-control-v1'
    old_design = json.loads((source/'design.json').read_text())
    snapshot = source/'amplitude_quadrature_before_covariance.py'
    # The one changed dependency is archived byte-for-byte, not silently rehashed.
    for path,digest in old_design['hashes'].items():
        actual = snapshot if path=='scripts/sparc_amplitude_quadrature.py' else root/path
        assert hashlib.sha256(actual.read_bytes()).hexdigest()==digest
    cases = old_design['cases']
    paths = [source/'design.json',snapshot,Path(__file__),
             root/'docs/sparc_known_covariance_protocol_20260925.md']
    paths.extend(root/'scripts'/name for name in ('sparc_amplitude_quadrature.py',
        'sparc_covariance.py','sparc_angle_prior_audit.py','sparc_predictive_statistic.py'))
    baseline = {}
    for case in cases:
        path = source/(case['name']+'.json')
        paths.append(path)
        result = json.loads(path.read_text())
        assert result['passed']
        baseline[case['name']] = result['runs'][-1]['probability']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/sparc-known-covariance-control-v1'
    out.mkdir(exist_ok=False)
    workers = min(32,len(os.sched_getaffinity(0)),len(cases))
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,workers=workers,
        expected=[c['name'] for c in cases],source='Unchanged cases in hashed source design'),indent=2)+'\n')
    results = {}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(evaluate,c):c['name'] for c in cases}
        for future in as_completed(futures):
            result = future.result()
            assert result['name']==futures[future]
            results[result['name']] = result
            (out/(result['name']+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    assert set(results)=={c['name'] for c in cases}
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    branches = []
    for rho in (.5,.9):
        branch = [c for c in cases if c['rho']==rho]
        passed = all(results[c['name']]['passed'] for c in branch)
        summary = dict(rho=rho,count=len(branch),all_passed=passed)
        if passed:
            p = np.array([results[c['name']]['runs'][-1]['probability'] for c in branch])
            delta = p-np.array([baseline[c['name']] for c in branch])
            summary.update(mean=float(p.mean()),minimum=float(p.min()),maximum=float(p.max()),
                below_005=int(sum(p<.05)),below_001=int(sum(p<.01)),
                paired_mean_change=float(delta.mean()),
                paired_standard_error=float(delta.std(ddof=1)/np.sqrt(len(delta))))
        branches.append(summary)
    summary = dict(total=len(results),passed=sum(r['passed'] for r in results.values()),branches=branches,
                   limits='Known synthetic covariance only; no real covariance estimate or uniform probability claim')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
