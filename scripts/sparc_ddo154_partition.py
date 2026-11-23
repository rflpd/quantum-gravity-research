"""Strictly bounded conditional GP fits with prior-volume recombination."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import warnings
import numpy as np
from scipy.special import logsumexp
from scripts.sparc_partition_control import REGIONS, prior_mass, recombine, StrictLikelihood, BudgetExhausted
from scripts.sparc_ddo154_nested import prior_transform
from scripts.sparc_ddo154_impact import model_terms
from scripts.sparc_ddo154_nested_refinement import compare


def conditional_transform(unit, region):
    unit = np.array(unit, dtype=float, copy=True)
    bounds = REGIONS[region]
    unit[3:] = bounds[:, 0]+unit[3:]*(bounds[:, 1]-bounds[:, 0])
    return prior_transform(unit)


def combine_arrays(arrays, probabilities):
    if len(arrays) != 4 or len(probabilities) != 4 or not np.isclose(np.sum(probabilities), 1):
        raise ValueError('Four normalized region probabilities required')
    if np.any(np.asarray(probabilities) <= 0):
        raise ValueError('All regions must contribute')
    samples = np.concatenate([a['samples'] for a in arrays])
    logweights = np.concatenate([a['logwt']-logsumexp(a['logwt'])+np.log(p)
                                 for a, p in zip(arrays, probabilities)])
    assert np.isclose(logsumexp(logweights), 0., atol=1e-12)
    return samples, logweights


def run(job):
    import dynesty
    model, base, region, data, folder = job
    seed = base+10*(region+1)
    path = Path(folder)/(model+'-'+str(base)+'-r'+str(region))
    limited = StrictLikelihood(lambda p:model_terms(p, data, model, True)['log_likelihood'], 250000)
    sampler = None
    record = dict(name=model, base_seed=base, seed=seed, region=region,
                  prior_mass=prior_mass(REGIONS[region]), cap=250000)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        try:
            sampler = dynesty.NestedSampler(limited, lambda u:conditional_transform(u, region),
                5, nlive=400, bound='multi', sample='rslice', slices=5, rstate=np.random.default_rng(seed))
            for _ in sampler.sample(dlogz=.02):
                pass
            partial = sampler.results
            remaining = float(np.logaddexp(0, np.max(sampler.live_logl)+partial.logvol[-1]-partial.logz[-1]))
            for _ in sampler.add_live_points():
                pass
            r = sampler.results
            w = np.exp(r.logwt-logsumexp(r.logwt))
            ess = float(1/(w@w))
            finite = all(np.isfinite(v).all() for v in (r.samples, r.logwt, r.logl, r.logz)) and np.isfinite(r.logzerr[-1])
            np.savez_compressed(path.with_suffix('.npz'), samples=r.samples, logwt=r.logwt,
                logl=r.logl, logz=r.logz, logzerr=r.logzerr, logvol=r.logvol, ncall=r.ncall)
            record.update(status='complete', logz=float(r.logz[-1]), logz_error=float(r.logzerr[-1]),
                remaining=remaining, weight_ess=ess, run_gate=bool(finite and remaining < .02 and r.logzerr[-1] < .25 and ess >= 1000))
        except BudgetExhausted:
            record.update(status='budget_exhausted', run_gate=False)
            if sampler is not None:
                r = sampler.results
                np.savez_compressed(path.with_suffix('.npz'), partial_samples=r.samples,
                    partial_logwt=r.logwt, partial_logl=r.logl, live_u=sampler.live_u,
                    live_v=sampler.live_v, live_logl=sampler.live_logl)
        except Exception as error:
            record.update(status='error', run_gate=False, error=repr(error))
    record.update(calls=limited.calls, warnings=[str(w.message) for w in caught])
    assert limited.calls <= 250000
    if path.with_suffix('.npz').exists():
        record['archive'] = str(path.with_suffix('.npz'))
        record['archive_sha256'] = hashlib.sha256(path.with_suffix('.npz').read_bytes()).hexdigest()
    path.with_suffix('.json').write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
    return record


def combine_results(rows, folder):
    if len(rows) != 4 or sorted(r['region'] for r in rows) != list(range(4)):
        raise ValueError('Exactly one result per region required')
    rows = sorted(rows, key=lambda r:r['region'])
    model, seed = rows[0]['name'], rows[0]['base_seed']
    assert all(r['name'] == model and r['base_seed'] == seed for r in rows)
    if not all(r['run_gate'] for r in rows):
        return dict(name=model, seed=seed, status='withheld_region_failure', run_gate=False)
    from dynesty.utils import quantile
    total, probabilities = recombine([r['logz'] for r in rows], [r['prior_mass'] for r in rows])
    arrays = []
    for r in rows:
        p = Path(r['archive'])
        assert hashlib.sha256(p.read_bytes()).hexdigest() == r['archive_sha256']
        with np.load(p) as a:
            arrays.append(dict(samples=a['samples'].copy(), logwt=a['logwt'].copy()))
    samples, logweights = combine_arrays(arrays, probabilities)
    weights = np.exp(logweights)
    path = Path(folder)/(model+'-'+str(seed)+'-combined.npz')
    np.savez_compressed(path, samples=samples, normalized_logwt=logweights)
    return dict(name=model, seed=seed, status='recombined', run_gate=True, logz=total,
        logz_error=float(np.sqrt(sum((p*r['logz_error'])**2 for p, r in zip(probabilities, rows)))),
        region_probabilities=probabilities.tolist(), weight_ess=float(1/(weights@weights)),
        quantiles_16_50_84=[np.asarray(quantile(samples[:, i], [.16, .5, .84], weights=weights)).tolist() for i in range(5)],
        upper_length_mass=float(weights[samples[:, 4] > 2.9].sum()), archive=str(path),
        archive_sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def main():
    root = Path(__file__).resolve().parents[1]
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        assert os.environ.get(key) == '1'
    identity = root/'data/raw/sparc-cds-identity-v1/identity.json'
    control = root/'data/derived/sparc-partition-control-v1/summary.json'
    assert json.loads(control.read_text())['passed']
    data = np.array(json.loads(identity.read_text())['data'])
    old_paths = [root/'data/derived'/d/'summary.json' for d in ('sparc-ddo154-nested-v2', 'sparc-ddo154-crossmethod-v1')]
    paths = [Path(__file__), identity, control, *old_paths,
        root/'scripts/sparc_partition_control.py', root/'scripts/sparc_ddo154_nested.py',
        root/'scripts/sparc_ddo154_impact.py', root/'scripts/sparc_ddo154_nested_refinement.py',
        root/'docs/sparc_ddo154_partition_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/sparc-ddo154-partition-v1'
    out.mkdir(exist_ok=False)
    jobs = [(m, s, r, data, str(out)) for m in ('iso_literal', 'iso_density') for s in (10401, 10402) for r in range(4)]
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, workers=16,
        jobs=[dict(model=m, base_seed=s, region=r, seed=s+10*(r+1)) for m,s,r,d,f in jobs],
        settings=dict(nlive=400, slices=5, dlogz=.02, strict_cap=250000),
        packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()}), indent=2)+'\n')
    rows = []
    with ProcessPoolExecutor(max_workers=16) as pool:
        futures = [pool.submit(run, j) for j in jobs]
        for f in as_completed(futures):
            r = f.result()
            rows.append(r)
            print(json.dumps({k:r[k] for k in ('name','base_seed','region','calls','status','run_gate')}), flush=True)
    combined = [combine_results([r for r in rows if r['name'] == m and r['base_seed'] == s], out)
                for m in ('iso_literal', 'iso_density') for s in (10401, 10402)]
    comparisons = []
    historical = [r for p in old_paths for r in json.loads(p.read_text())['runs']]
    for model in ('iso_literal', 'iso_density'):
        a, b = [r for r in combined if r['name'] == model]
        entry = dict(name=model, qualified=False)
        if a['run_gate'] and b['run_gate']:
            check = compare(a, b)
            region_gate = bool(np.max(np.abs(np.array(a['region_probabilities'])-b['region_probabilities'])) <= .03)
            pairs = []
            for region in range(4):
                x, y = [r for r in rows if r['name'] == model and r['region'] == region]
                pairs.append(bool(abs(x['logz']-y['logz']) <= max(.5, 3*np.hypot(x['logz_error'], y['logz_error']))))
            entry.update(recombined=check, region_probability_gate=region_gate, conditional_logz_gates=pairs,
                qualified=check['passed'] and region_gate and all(pairs),
                historical_comparisons=[compare(n,o) for n in (a,b) for o in historical if o['name'] == model])
        comparisons.append(entry)
    for r in rows+combined:
        if 'archive' in r:
            assert hashlib.sha256(Path(r['archive']).read_bytes()).hexdigest() == r['archive_sha256']
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p,h in hashes.items())
    (out/'summary.json').write_text(json.dumps(dict(runs=rows, combined=combined, comparisons=comparisons), indent=2, allow_nan=False)+'\n')
    print(json.dumps(comparisons), flush=True)


if __name__ == '__main__':
    main()
