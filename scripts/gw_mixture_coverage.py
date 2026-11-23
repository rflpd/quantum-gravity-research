"""Frozen finite-category coverage experiments; no real campaign calibration."""
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REPS = 100000
SEED = 20260924
Z = 1.959963984540054


def evaluate(counts, ratio, weights, generated, truth, exact=None, reference=None):
    m = counts.sum(axis=1)
    assert np.all(m > 1)
    mean = np.sum(counts*weights*ratio, axis=1)/generated
    v = np.sum(counts*weights*(m[:, None]/np.asarray(generated)[..., None]*ratio-mean[:, None])**2,
               axis=1)/(m*(m-1))
    empirical = float(np.var(mean, ddof=1))
    covered = abs(mean-truth) <= Z*np.sqrt(v)
    result = dict(truth=float(truth), mean=float(mean.mean()), bias=float(mean.mean()-truth),
                  empirical_variance=empirical, mean_eq13_variance=float(v.mean()),
                  variance_ratio=float(v.mean()/empirical),
                  nominal95_coverage=float(covered.mean()),
                  coverage_monte_carlo_se=float(np.sqrt(covered.mean()*(1-covered.mean())/REPS)),
                  recovered_count_range=[int(m.min()),int(m.max())])
    if exact is not None:
        result['analytic_variance'] = float(exact)
        assert abs(empirical/exact-1) < .03
    if reference is not None:
        result['reference_mean_variance'] = float(reference.mean())
        result['reference_nominal95_coverage'] = float(np.mean(abs(mean-truth) <= Z*np.sqrt(reference)))
        assert abs(reference.mean()/exact-1) < .03
    return result


def fixed(rng, q, target, detect, n):
    prob = q*detect
    c = rng.multinomial(n, [*prob, 1-prob.sum()], size=REPS)[:, :2]
    r = target/q
    truth = target@detect
    sums = c@r
    squares = c@(r*r)
    ref = (squares-sums*sums/n)/(n*(n-1))
    exact = (prob@(r*r)-truth*truth)/n
    return evaluate(c, r, np.ones(2), n, truth, exact, ref)


def run():
    rng = np.random.default_rng(SEED)
    q = np.array([.5,.5])
    target = np.array([.8,.2])
    detect = np.array([.2,.8])
    results = {}
    results['fixed_constant_ratio'] = fixed(rng, q, q, np.array([.2,.2]), 2000)
    results['fixed_variable_ratio'] = fixed(rng, q, target, detect, 2000)
    accept = np.array([.4,.8])
    accprob = q@accept
    generated = 500+rng.negative_binomial(500, accprob, size=REPS)
    prob = q*detect/accprob
    c = rng.multinomial(500, [*prob,1-prob.sum()], size=REPS)[:, :2]
    results['acceptance_stopped_variable_ratio'] = evaluate(c, target/q, np.ones(2), generated, target@detect)
    results['acceptance_stopped_variable_ratio']['generated_count_range'] = [int(generated.min()),int(generated.max())]
    # Fixed detection count isolates the conditional spread addressed by Eq13.
    c = rng.multinomial(1000, q*detect/(q@detect), size=REPS)
    conditional_exact = 1000/2000**2*((q*detect/(q@detect))@((target/q)**2)
                                     - ((q*detect/(q@detect))@(target/q))**2)
    results['fixed_recovered_count_conditional'] = evaluate(c, target/q, np.ones(2), 2000, target@detect, conditional_exact)
    n = np.array([1000,2000])
    t = np.array([.3,.7])
    qs = np.array([[.2,.8],[.8,.2]])
    ds = np.array([[.2,.8],[.7,.3]])
    p = np.array([.6,.4])
    counts, ratios, weights = [], [], []
    ref = np.zeros(REPS)
    exact = truth = 0.
    for j in range(2):
        prob = qs[j]*ds[j]
        c = rng.multinomial(n[j], [*prob,1-prob.sum()], size=REPS)[:, :2]
        r = p/qs[j]
        counts.append(c); ratios.extend(r); weights.extend([t[j]*n.sum()/n[j]]*2)
        sums, squares = c@r, c@(r*r)
        ref += t[j]**2*(squares-sums*sums/n[j])/(n[j]*(n[j]-1))
        exact += t[j]**2*(prob@(r*r)-(p@ds[j])**2)/n[j]
        truth += t[j]*(p@ds[j])
    results['disjoint_fixed_periods'] = evaluate(np.column_stack(counts), np.array(ratios),
                                                np.array(weights), n.sum(), truth, exact, ref)
    payload = dict(status='SYNTHETIC_COVERAGE_NOT_RELEASE_CALIBRATION', seed=SEED,
                   repetitions=REPS, numpy_version=np.__version__, cases=results,
                   script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   scope_sha256=hashlib.sha256((ROOT/'docs/gw_mixture_coverage_scope_20260924.md').read_bytes()).hexdigest())
    out = ROOT/'data/derived/gw-mixture-coverage-v1/result.json'
    if out.exists():
        assert json.loads(out.read_text()) == payload
        print('Exact seeded coverage replay passed.')
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(payload, indent=2)+'\n')
    print(json.dumps(payload, indent=2))


if __name__ == '__main__':
    run()
