"""Analytic scalar control: random nuisance draws are not marginalization."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.stats import norm

ROOT = Path(__file__).resolve().parents[1]


def main():
    # One whitened datum, Gaussian amplitude uncertainty; not GW250114 data.
    d, mu, sigma, tau = 1.2, 0.4, 0.7, 0.5
    rows = []
    for q in [0., 0.5, 1.]:
        variance = sigma**2 + q*q*tau*tau
        exact = norm.pdf(d, loc=q*mu, scale=np.sqrt(variance))
        numerical, error = quad(lambda a: norm.pdf(d, q*a, sigma)*norm.pdf(a, mu, tau),
                                -np.inf, np.inf, epsabs=1e-12, epsrel=1e-12)
        mean_log = -0.5*np.log(2*np.pi*sigma*sigma)-((d-q*mu)**2+q*q*tau*tau)/(2*sigma*sigma)
        assert abs(numerical-exact) < 1e-10
        assert np.log(exact) >= mean_log-1e-12
        if q == 0:
            assert abs(np.log(exact)-mean_log) < 1e-12
        else:
            assert np.log(exact)-mean_log > 0
        rows.append(dict(q=q, marginalized_likelihood=float(exact),
                         quadrature=float(numerical), quadrature_error=float(error),
                         log_marginal_minus_mean_log=float(np.log(exact)-mean_log)))
    result = dict(scope='Synthetic analytic identity, not empirical sampler-bias estimate',
                  model='d=q*a+noise; a~Normal(mu,tau^2); noise~Normal(0,sigma^2)',
                  parameters=dict(d=d, mu=mu, sigma=sigma, tau=tau), rows=rows)
    target = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1/marginal_control.json'
    encoded = json.dumps(result, indent=2)+'\n'
    if target.exists():
        assert target.read_text() == encoded
        print('Exact analytic-control replay PASS')
    else:
        target.write_text(encoded)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
