"""Analytic mixture control for prior partitions and strict evaluation budgets."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import warnings
import numpy as np
from scipy.special import logsumexp
from scipy.stats import norm

MEANS = np.array([[.2, .25], [.78, .82]])
SCALES = np.array([[.055, .09], [.07, .04]])
MIXTURE = np.array([.35, .65])
FULL = np.array([[0., 1.], [0., 1.]])
REGIONS = [np.array([x, y]) for x in ([0., 4/9], [4/9, 1.]) for y in ([0., .6], [.6, 1.])]


class BudgetExhausted(RuntimeError):
    pass


class StrictLikelihood:
    def __init__(self, function, cap):
        if not isinstance(cap, int) or cap < 1:
            raise ValueError('Positive integer cap required')
        self.function, self.cap, self.calls = function, cap, 0

    def __call__(self, value):
        if self.calls >= self.cap:
            raise BudgetExhausted('Strict likelihood budget exhausted')
        self.calls += 1
        return self.function(value)


def loglike(point):
    delta = (np.asarray(point)-MEANS)/SCALES
    terms = np.log(MIXTURE)-np.log(2*np.pi)-np.log(SCALES).sum(axis=1)-.5*(delta*delta).sum(axis=1)
    return float(logsumexp(terms))


def prior_mass(bounds):
    return float(np.prod(bounds[:, 1]-bounds[:, 0]))


def exact_integral(bounds):
    upper = norm.cdf((bounds[:, 1]-MEANS)/SCALES)
    lower = norm.cdf((bounds[:, 0]-MEANS)/SCALES)
    return float(MIXTURE@np.prod(upper-lower, axis=1))


def recombine(logz, masses):
    logz, masses = np.asarray(logz), np.asarray(masses)
    if logz.shape != masses.shape or not np.isfinite(logz).all() or not np.isfinite(masses).all() or np.any(masses <= 0) or not np.isclose(masses.sum(), 1., atol=1e-14, rtol=0):
        raise ValueError('Finite conditional evidences and normalized positive prior masses required')
    joint = logz+np.log(masses)
    total = float(logsumexp(joint))
    return total, np.exp(joint-total)


def run(job):
    import dynesty
    name, seed, bounds, folder, cap, nlive, target = job
    limited = StrictLikelihood(loglike, cap)
    sampler = None
    path = Path(folder)/(name+'-'+str(seed))
    result = dict(name=name, seed=seed, bounds=bounds.tolist(), prior_mass=prior_mass(bounds),
                  cap=cap, nlive=nlive, target=target)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        try:
            sampler = dynesty.NestedSampler(limited, lambda u:bounds[:, 0]+u*(bounds[:, 1]-bounds[:, 0]),
                2, nlive=nlive, bound='multi', sample='rslice', slices=5, rstate=np.random.default_rng(seed))
            for _ in sampler.sample(dlogz=target):
                pass
            partial = sampler.results
            remaining = float(np.logaddexp(0, np.max(sampler.live_logl)+partial.logvol[-1]-partial.logz[-1]))
            for _ in sampler.add_live_points():
                pass
            r = sampler.results
            weights = np.exp(r.logwt-logsumexp(r.logwt))
            ess = float(1/(weights@weights))
            np.savez_compressed(path.with_suffix('.npz'), samples=r.samples, logwt=r.logwt,
                logl=r.logl, logz=r.logz, logzerr=r.logzerr, logvol=r.logvol, ncall=r.ncall)
            posterior = [float(weights[(r.samples[:, 0] >= b[0, 0]) & (r.samples[:, 0] < b[0, 1]) &
                (r.samples[:, 1] >= b[1, 0]) & (r.samples[:, 1] < b[1, 1])].sum()) for b in REGIONS]
            expected = np.log(exact_integral(bounds)/prior_mass(bounds))
            result.update(status='complete', logz=float(r.logz[-1]), logz_error=float(r.logzerr[-1]),
                remaining=remaining, weight_ess=ess, expected_logz=float(expected), region_weights=posterior,
                run_gate=bool(remaining < target and np.isfinite(r.logz[-1]) and np.isfinite(r.logzerr[-1])
                              and r.logzerr[-1] < .25 and ess >= 500),
                exact_gate=bool(abs(r.logz[-1]-expected) < .3))
        except BudgetExhausted:
            result.update(status='budget_exhausted', run_gate=False)
            if sampler is not None:
                r = sampler.results
                np.savez_compressed(path.with_suffix('.npz'), partial_samples=r.samples,
                    partial_logwt=r.logwt, partial_logl=r.logl, live_u=sampler.live_u,
                    live_v=sampler.live_v, live_logl=sampler.live_logl)
                result['partial_state_saved'] = True
            else:
                result['partial_state_saved'] = False
    result.update(calls=limited.calls, warnings=[str(w.message) for w in caught])
    assert limited.calls <= cap
    if path.with_suffix('.npz').exists():
        result['archive_sha256'] = hashlib.sha256(path.with_suffix('.npz').read_bytes()).hexdigest()
    path.with_suffix('.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    return result


def main():
    root = Path(__file__).resolve().parents[1]
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        assert os.environ.get(key) == '1'
    out = root/'data/derived/sparc-partition-control-v1'
    out.mkdir(exist_ok=False)
    paths = [Path(__file__), root/'docs/sparc_partition_control_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    masses = np.array([prior_mass(b) for b in REGIONS])
    exact_z = exact_integral(FULL)
    exact_weights = np.array([exact_integral(b)/exact_z for b in REGIONS])
    jobs = [(name, base+offset, b, str(out), 60000, 200, .02) for base in (10301, 10302)
            for name, offset, b in [('full', 0, FULL)]+[('region'+str(i), 10*(i+1), b) for i, b in enumerate(REGIONS)]]
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, prior_masses=masses.tolist(),
        exact_logz=float(np.log(exact_z)), exact_weights=exact_weights.tolist(),
        seeds=[j[1] for j in jobs], workers=10,
        packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()}), indent=2)+'\n')
    with ProcessPoolExecutor(max_workers=10) as pool:
        results = list(pool.map(run, jobs))
    exhaustion = run(('exhaustion', 10399, FULL, str(out), 251, 64, .001))
    checks = []
    for i, base in enumerate((10301, 10302)):
        batch = results[5*i:5*i+5]
        check = dict(seed=base, passed=False)
        if all(r['status'] == 'complete' for r in batch):
            total, weights = recombine([r['logz'] for r in batch[1:]], masses)
            checks_numeric = dict(recombined_exact=abs(total-np.log(exact_z)) < .3,
                full_agreement=abs(total-batch[0]['logz']) < .3,
                partition_weights=np.max(np.abs(weights-exact_weights)) < .06,
                full_weights=np.max(np.abs(np.array(batch[0]['region_weights'])-exact_weights)) < .06)
            check.update(logz=total, weights=weights.tolist(), gates={k:bool(v) for k, v in checks_numeric.items()},
                passed=bool(all(checks_numeric.values()) and all(r['run_gate'] and r['exact_gate'] for r in batch)))
        checks.append(check)
    budget_pass = exhaustion['status'] == 'budget_exhausted' and exhaustion['calls'] == 251 and 'logz' not in exhaustion
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    summary = dict(runs=results, exhaustion=exhaustion, comparisons=checks, budget_pass=budget_pass,
                   passed=all(c['passed'] for c in checks) and budget_pass)
    (out/'summary.json').write_text(json.dumps(summary, indent=2, allow_nan=False)+'\n')
    print(json.dumps(dict(comparisons=checks, budget_pass=budget_pass, passed=summary['passed'])))


if __name__ == '__main__':
    main()
