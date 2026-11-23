"""Frozen higher-live/random-slice crosscheck; old and refined gates stay separate."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import numpy as np
from scripts.sparc_ddo154_nested import run


def compare(a,b):
    qa,qb = np.array(a['quantiles_16_50_84']),np.array(b['quantiles_16_50_84'])
    width = ((qa[:,2]-qa[:,0])+(qb[:,2]-qb[:,0]))/2
    delta = np.abs(qa-qb)
    quantiles = bool(np.all(delta<=.15*width[:,None]))
    logz = abs(a['logz']-b['logz'])<=max(.5,3*np.hypot(a['logz_error'],b['logz_error']))
    tail_delta = abs(a['upper_length_mass']-b['upper_length_mass'])
    tail_tolerance = max(.001,.5*(a['upper_length_mass']+b['upper_length_mass'])/2)
    return dict(seeds=[a['seed'],b['seed']],quantile_gate=quantiles,logz_gate=bool(logz),
        upper_tail_gate=bool(tail_delta<=tail_tolerance),tail_difference=tail_delta,
        tail_tolerance=tail_tolerance,quantile_absolute_differences=delta.tolist(),
        quantile_tolerances=(.15*width).tolist(),
        passed=bool(a['run_gate'] and b['run_gate'] and quantiles and logz and tail_delta<=tail_tolerance))


def main():
    root = Path(__file__).resolve().parents[1]
    for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(variable)=='1'
    source = root/'data/derived/sparc-ddo154-nested-v2'
    snapshot = source/'runner_before_refinement.py'
    design = json.loads((source/'design.json').read_text())
    for path,digest in design['hashes'].items():
        actual = snapshot if path=='scripts/sparc_ddo154_nested.py' else root/path
        assert hashlib.sha256(actual.read_bytes()).hexdigest()==digest
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    data = np.array(json.loads(identity.read_text())['data'])
    out = root/'data/derived/sparc-ddo154-nested-refinement-v1'
    out.mkdir(exist_ok=False)
    paths = [source/'summary.json',source/'design.json',snapshot,identity,Path(__file__),
        root/'scripts/sparc_ddo154_nested.py',root/'scripts/sparc_ddo154_impact.py',
        root/'docs/sparc_ddo154_refinement_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    settings = dict(nlive=800,sample='rslice',dlogz=.02,cap=600000,min_ess=2000,max_logz_error=.2)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,settings=settings,seeds=[10021,10022],workers=4,
        packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()}),indent=2)+'\n')
    with ProcessPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(run,('control',s,data,str(out)),dict(sample='rslice')) for s in (10021,10022)]
        controls = [f.result() for f in futures]
    if not all(c['control_gate'] for c in controls):
        (out/'summary.json').write_text(json.dumps(dict(controls=controls,status='control_failed_no_real_runs'),indent=2)+'\n')
        return
    jobs = [(m,s,data,str(out)) for m in ('iso_literal','iso_density') for s in (10021,10022)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(run,j,settings) for j in jobs]
        results = [f.result() for f in futures]
    previous = json.loads((source/'summary.json').read_text())['runs']
    comparisons = []
    for model in ('iso_literal','iso_density'):
        new = [r for r in results if r['name']==model]
        old = [r for r in previous if r['name']==model]
        comparisons.append(dict(model=model,refined_pair=compare(*new),
            previous_rule_comparisons=[compare(a,b) for a in new for b in old]))
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    (out/'summary.json').write_text(json.dumps(dict(controls=controls,runs=results,comparisons=comparisons),indent=2)+'\n')
    print(json.dumps(comparisons),flush=True)


if __name__=='__main__':
    main()
