"""Conditional ideal Lambda-counter MDEV, not an instrument likelihood."""
import hashlib
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss

ROOT = Path(__file__).resolve().parents[1]
META = ROOT/'data/raw/cavity-methods-v1/noise_transcription.json'


def integrals(order, upper=1000):
    nodes, weights = leggauss(order)
    u = np.arange(upper)[:,None]+(nodes[None,:]+1)/2
    shape = np.sin(np.pi*u)**6
    return {a: float(np.sum(shape*u**(a-4)*weights[None,:]/2)*2/np.pi**4)
            for a in range(-2,3)}


def main():
    coefficients = json.loads(META.read_text())['coefficients']
    low, high = integrals(32), integrals(48)
    if max(abs(low[a]-high[a])/high[a] for a in high) > 1e-10:
        raise ValueError('Quadrature order check failed')
    # Known white-frequency MVAR coefficient is 1/4 under this convention.
    tail = {a: 2/np.pi**4*1000**(a-3)/(3-a) for a in high}
    if not high[0]-1e-12 <= .25 <= high[0]+tail[0]+1e-12:
        raise ValueError('White-frequency normalization check failed')
    prior = json.loads((ROOT/'data/derived/cavity-stability-pilot-v1/checks.json').read_text())
    rows = []
    for measured in prior['rows']:
        tau = measured['tau_s']
        terms = [c['value']*tau**(-c['index']-1)*high[c['index']] for c in coefficients]
        bound = sum(c['value']*tau**(-c['index']-1)*tail[c['index']] for c in coefficients)
        variance = sum(terms)
        rows.append({'tau_s': tau, 'predicted_lower': float(np.sqrt(variance)),
                     'predicted_upper_tail_only': float(np.sqrt(variance+bound)),
                     'observed_diagnostic': measured['mdev'],
                     'ratio_observed_to_conditional_prediction': measured['mdev']/float(np.sqrt(variance))})
    result = {'assumption': 'one-sided Sy=sum h_a f^a; ideal unit-halfwidth triangle; stationary differenced process; fixed mask independent of noise',
              'not_claimed': 'full covariance, confidence interval, calibrated transfer, or discovery',
              'integrals': high, 'absolute_tail_bounds': tail,
              'max_quadrature_relative_change': max(abs(low[a]-high[a])/high[a] for a in high),
              'hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in [Path(__file__), META]}, 'rows': rows}
    out = ROOT/'data/derived/cavity-noise-prediction-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
