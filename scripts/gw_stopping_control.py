"""Count-aware inverse-binomial control with independent mark observations."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import nbinom

ROOT = Path(__file__).resolve().parents[1]


def run():
    rng = np.random.default_rng(20260925)
    reps = 100000
    a = .6
    mark_probs = np.array([.1,.4,.1])/a
    mark_values = np.array([1.6,.4,0.])
    ey = mark_probs@mark_values
    vary = mark_probs@(mark_values**2)-ey**2
    cases = {}
    for k in (20,100,500):
        n = k+rng.negative_binomial(k, a, size=reps)
        counts = rng.multinomial(k, mark_probs, size=reps)
        y = counts@mark_values/k
        vy = (counts@(mark_values**2)-k*y*y)/(k*(k-1))
        ahat = (k-1)/(n-1)
        b = (k-1)*(k-2)/((n-1)*(n-2))
        va = ahat**2-b
        estimate = ahat*y
        vest = b*vy+va*y*y
        assert np.all(va >= -1e-15) and np.all(vest >= 0)
        # Numerically sum the stopping distribution independently of random draws.
        fail = np.arange(int(nbinom.ppf(1-1e-14, k, a))+1)
        probs = nbinom.pmf(fail, k, a)
        aa = (k-1)/(fail+k-1)
        bb = (k-1)*(k-2)/((fail+k-1)*(fail+k-2))
        assert abs(probs.sum()-1) < 1e-12
        assert abs(probs@aa-a) < 1e-12
        assert abs(probs@bb-a*a) < 1e-12
        ea2 = probs@(aa*aa)
        exact = ea2*vary/k+(ea2-a*a)*ey**2
        empirical = np.var(estimate, ddof=1)
        assert abs(empirical/exact-1) < .03
        assert abs(vest.mean()/exact-1) < .03
        truth = a*ey
        assert abs(estimate.mean()-truth) < 5*np.sqrt(exact/reps)
        coverage = np.mean(abs(estimate-truth) <= 1.959963984540054*np.sqrt(vest))
        cases[str(k)] = dict(truth=float(truth), mean=float(estimate.mean()),
                             uncorrected_mean=float(np.mean(k/n*y)),
                             exact_law_variance=float(exact), empirical_variance=float(empirical),
                             mean_variance_estimator=float(vest.mean()),
                             nominal95_normal_coverage=float(coverage),
                             coverage_monte_carlo_se=float(np.sqrt(coverage*(1-coverage)/reps)),
                             summed_stopping_law_mass=float(probs.sum()))
    result = dict(status='INDEPENDENT_SINGLE_STRATUM_STOPPING_TOY_ONLY', seed=20260925,
                  repetitions=reps, numpy_version=np.__version__, cases=cases,
                  real_campaign_applicability=False,
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  scope_sha256=hashlib.sha256((ROOT/'docs/gw_stopping_control_scope_20260924.md').read_bytes()).hexdigest())
    out = ROOT/'data/derived/gw-stopping-control-v1/result.json'
    if out.exists():
        assert json.loads(out.read_text()) == result
        print('Exact stopping-control replay passed.')
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    run()
