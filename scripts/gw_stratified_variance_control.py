"""Exact finite toy validation, not a variance estimate for the LVK campaign."""
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.stats import binom

ROOT = Path(__file__).resolve().parents[1]


def run():
    n = np.array([2, 3])
    t = np.array([.4, .6])
    p = np.array([.2, .8])
    probability, estimate, estimated_variance, pooled_variance = [], [], [], []
    for k in itertools.product(*(range(int(v)+1) for v in n)):
        k = np.array(k)
        probability.append(np.prod(binom.pmf(k, n, p)))
        estimate.append(np.sum(t*k/n))
        estimated_variance.append(np.sum(t*t*(k-k*k/n)/(n*(n-1))))
        # Treat all weighted generated samples as i.i.d.; includes nondetections.
        xsum = np.sum(n.sum()*t*k/n)
        x2sum = np.sum((n.sum()*t/n)**2*k)
        pooled_variance.append((x2sum-xsum*xsum/n.sum())/(n.sum()*(n.sum()-1)))
    probability, estimate = np.array(probability), np.array(estimate)
    mean = float(probability@estimate)
    exact = float(probability@((estimate-mean)**2))
    formula = float(np.sum(t*t*p*(1-p)/n))
    mean_estimator = float(probability@estimated_variance)
    assert np.isclose(probability.sum(), 1, atol=1e-14)
    assert np.isclose(mean, t@p, atol=1e-14)
    assert np.isclose(exact, formula, atol=1e-14)
    assert np.isclose(mean_estimator, formula, atol=1e-14)
    result = dict(status='EXACT_FIXED_STRATUM_TOY_ONLY', counts=n.tolist(),
                  time_fractions=t.tolist(), detection_probabilities=p.tolist(),
                  exhaustive_outcomes=len(probability), mean=mean,
                  exact_enumerated_variance=exact, analytic_variance=formula,
                  expected_stratum_variance_estimator=mean_estimator,
                  expected_naive_pooled_variance=float(probability@pooled_variance),
                  real_campaign_variance_certified=False,
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    out = ROOT/'data/derived/gw-stratified-variance-v1/result.json'
    if out.exists():
        assert json.loads(out.read_text()) == result
        print('Exact finite-outcome replay passed.')
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    run()
