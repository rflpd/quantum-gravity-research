"""Intersection-union attribution control on stationary compressed estimates."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import chi2

from clock_gls_controls import interval
from clock_mask_injections import ROOT


def statistics(draws, covariance):
    # Marginal estimator covariance gives the profile LR, not conditional covariance.
    q = [np.sum(draws[:, sl]*(draws[:, sl]@np.linalg.inv(covariance[sl, sl])), axis=1)
         for sl in [slice(0, 2), slice(2, 4)]]
    d = np.column_stack([np.eye(2), -np.eye(2)])
    delta = draws@d.T
    incompatibility = np.sum(delta*(delta@np.linalg.inv(d@covariance@d.T)), axis=1)
    return q[0], q[1], incompatibility


def main():
    source = ROOT/'data/derived/clock-predictive-controls-v1/checks.json'
    old = json.loads(source.read_text())
    v = np.array(old['coefficient_covariance'])
    # Impose constant coefficients across halves, retaining arbitrary site amplitudes.
    mapping = np.zeros((8, 4))
    mapping[:4, :2] = np.tile(np.eye(2), (2, 1))
    mapping[4:, 2:] = np.tile(np.eye(2), (2, 1))
    precision_mapping = np.linalg.solve(v, mapping)
    covariance = np.linalg.inv(mapping.T@precision_mapping)
    factor = np.linalg.cholesky(covariance)
    threshold = float(chi2.ppf(.95, 2))
    records = []
    for seed in [20260930, 20261001]:
        noise = np.random.default_rng(seed).normal(size=(16384, 4))@factor.T
        for phase in [0., np.pi/4, np.pi/2]:
            unit = np.tile([np.cos(phase), np.sin(phase)], 2)
            norm = np.sqrt(unit@np.linalg.solve(covariance, unit))
            for snr in [0., 3., 5., 10., 30.]:
                mean = unit*snr/norm
                for name, mask in [('common', np.ones(4)),
                                   ('NPL_only', np.array([1., 1., 0., 0.])),
                                   ('PTB_only', np.array([0., 0., 1., 1.]))]:
                    qn, qp, bad = statistics(noise+mean*mask, covariance)
                    accept = (qn > threshold)&(qp > threshold)
                    records.append({'seed': seed, 'phase': phase, 'common_reference_SNR': snr,
                                    'case': name, 'both_sites': interval(int(accept.sum()), len(noise)),
                                    'both_and_compatible': interval(int((accept&(bad <= threshold)).sum()), len(noise))})
    result = {
        'scope': 'Known Gaussian covariance, stationary compressed coefficients, single fixed frequency; not physical discovery significance',
        'source_receipt_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'coefficient_covariance': covariance.tolist(), 'mapping': mapping.tolist(),
        'component_threshold': threshold, 'component_alpha': .05,
        'trials_per_seed': 16384, 'records': records,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    out = ROOT/'data/derived/clock-union-controls-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    for snr in [0., 3., 5., 10., 30.]:
        selected = [r for r in records if r['common_reference_SNR'] == snr]
        print(snr, {case: [min(r['both_sites']['fraction'] for r in selected if r['case'] == case),
                           max(r['both_sites']['fraction'] for r in selected if r['case'] == case)]
                    for case in ['common', 'NPL_only', 'PTB_only']})


if __name__ == '__main__':
    main()
