"""One fixed higher-acceptance trial, preserving old pilots and qualification gates."""
from concurrent.futures import ProcessPoolExecutor,as_completed
import hashlib
import importlib.metadata
import json
import multiprocessing
import os
from pathlib import Path
import platform
import numpy as np
from scripts.sparc_ddo154_posterior import worker,diagnose


def main():
    root = Path(__file__).resolve().parents[1]
    for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(var)=='1'
    source = root/'data/derived/sparc-ddo154-posterior-v1'
    snapshot = source/'posterior_runner_before_acceptance_trial.py'
    original = json.loads((source/'design.json').read_text())
    for path,digest in original['hashes'].items():
        actual = snapshot if path=='scripts/sparc_ddo154_posterior.py' else root/path
        assert hashlib.sha256(actual.read_bytes()).hexdigest()==digest
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    data = np.array(json.loads(identity.read_text())['data'])
    out = root/'data/derived/sparc-ddo154-acceptance-v1'
    out.mkdir(exist_ok=False)
    old_jobs = {j['name']:j for j in original['jobs']}
    jobs = []
    for index,model in enumerate(('nfw','iso_literal','iso_density')):
        old = old_jobs[model+'-True']
        jobs.append((old['name'],model,True,np.array(old['starts']),data,old['cpus'],9901+index,str(out)))
    paths = [source/'design.json',source/'summary.json',snapshot,identity,Path(__file__),
             root/'scripts/sparc_ddo154_posterior.py',root/'scripts/sparc_ddo154_impact.py',
             root/'docs/sparc_ddo154_acceptance_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    design = dict(hashes=hashes,target_accept=.99,python=platform.python_version(),
        packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()},
        jobs=[dict(name=j[0],starts=j[3].tolist(),cpus=j[5],seed=j[6]) for j in jobs])
    (out/'design.json').write_text(json.dumps(design,indent=2)+'\n')
    results = []
    with ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('spawn')) as pool:
        for future in as_completed([pool.submit(worker,j,.99) for j in jobs]):
            result = diagnose(future.result(),out)
            (out/(result['name']+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
            results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k!='final_inverse_mass_matrix'}),flush=True)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    (out/'summary.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
