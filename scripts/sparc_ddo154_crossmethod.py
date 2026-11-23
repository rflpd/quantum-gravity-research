"""Bounded, predeclared cross-proposal DDO154 GP replication."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import importlib.metadata
from itertools import combinations
import json
import os
from pathlib import Path
import numpy as np
from scripts.sparc_ddo154_nested import run
from scripts.sparc_ddo154_nested_refinement import compare


def main():
    root = Path(__file__).resolve().parents[1]
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        assert os.environ.get(key) == '1'
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    previous = root/'data/derived/sparc-ddo154-nested-v2/summary.json'
    calibration = root/'data/derived/sparc-nested-calibration-v1/summary.json'
    out = root/'data/derived/sparc-ddo154-crossmethod-v1'
    out.mkdir(exist_ok=False)
    paths = [identity, previous, calibration, Path(__file__),
             root/'scripts/sparc_ddo154_nested.py',
             root/'scripts/sparc_ddo154_nested_refinement.py',
             root/'scripts/sparc_ddo154_impact.py',
             root/'docs/sparc_ddo154_crossmethod_protocol_20260925.md']
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    settings = dict(nlive=800, dlogz=.02, cap=600000, min_ess=2000, max_logz_error=.2)
    seeds = dict(rslice=[10201, 10202], unif=[10203, 10204])
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, settings=settings,
        seeds=seeds, workers=8, packages={d.metadata['Name']: d.version
        for d in importlib.metadata.distributions()}), indent=2)+'\n')
    data = np.array(json.loads(identity.read_text())['data'])
    with ProcessPoolExecutor(max_workers=8) as pool:
        futures = []
        for method, method_seeds in seeds.items():
            folder = out/method
            folder.mkdir()
            for model in ('iso_literal', 'iso_density'):
                for seed in method_seeds:
                    futures.append(pool.submit(run, (model, seed, data, str(folder)),
                                               dict(settings, sample=method)))
        results = [f.result() for f in futures]
    old = json.loads(previous.read_text())['runs']
    comparisons = []
    for model in ('iso_literal', 'iso_density'):
        new = [r for r in results if r['name'] == model]
        pairs = [compare(a, b) for a, b in combinations(new, 2)]
        comparisons.append(dict(model=model, new_pairs=pairs,
            crossmethod_qualified=all(p['passed'] for p in pairs),
            historical_pairs=[compare(a, b) for a in new for b in old if b['name'] == model]))
    for r in results:
        path = out/r['settings']['sample']/(r['name']+'-'+str(r['seed'])+'.npz')
        assert hashlib.sha256(path.read_bytes()).hexdigest() == r['sample_sha256']
        with np.load(path) as samples:
            for key in ('samples', 'logwt', 'logl', 'logz'):
                assert np.isfinite(samples[key]).all(), (path, key)
            assert np.isfinite(samples['logzerr'][-1])
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    (out/'summary.json').write_text(json.dumps(dict(runs=results, comparisons=comparisons,
        hashes_verified=True), indent=2, allow_nan=False)+'\n')
    print(json.dumps(comparisons), flush=True)


if __name__ == '__main__':
    main()
