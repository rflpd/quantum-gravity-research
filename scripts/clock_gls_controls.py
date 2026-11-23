"""Conditional GLS diagnostics with known hypothetical two-site OU covariance."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import chi2

from clock_mask_injections import masks, ou, residualize, ROOT


def whiten(t, site, values, tau=3000., correlation=.5):
    stationary = np.array([[1., correlation], [correlation, 1.]])
    covariance = stationary.copy()
    state = np.zeros((2, values.shape[1]))
    result = np.empty_like(values)
    for i, (time, s) in enumerate(zip(t, site)):
        if i:
            dt = time - t[i-1]
            assert dt >= 0
            decay = np.exp(-dt / tau)
            state *= decay
            covariance = decay**2 * covariance + (-np.expm1(-2 * dt / tau)) * stationary
        variance = covariance[s, s]
        assert variance > 0
        innovation = values[i] - state[s]
        result[i] = innovation / np.sqrt(variance)
        gain = covariance[:, s] / variance
        state += gain[:, None] * innovation
        covariance -= np.outer(gain, covariance[s].copy())
        covariance = (covariance + covariance.T) / 2
    return result


def interval(count, n):
    p, z = count / n, 1.959963984540054
    center = (p + z*z/(2*n)) / (1+z*z/n)
    half = z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return {'count': int(count), 'trials': n, 'fraction': p,
            'wilson_95_interval': [center-half, center+half]}


def bases(t, site, tau):
    nuisance = np.column_stack([(site == j) * v for j in range(2)
                                for v in [np.ones(len(t)), (t-t.mean())/np.ptp(t)]])
    k = np.array([-6.01, 6.95])[site]
    h = 1 / (1 + 2j*np.pi*1e-4*np.array([30., 100.])[site])
    wave = h*np.exp(2j*np.pi*1e-4*t)
    x = k[:, None]*np.column_stack([wave.real, -wave.imag])
    independent = np.column_stack([x*(site == j)[:, None] for j in range(2)])
    w = whiten(t, site, np.column_stack([nuisance, x, independent]), tau)
    common = residualize(w[:, 4:6], w[:, :4])
    separate = residualize(w[:, 6:], w[:, :4])
    qc = np.linalg.qr(common, mode='reduced')[0]
    # Two additional orthonormal directions measure incompatibility with common alpha.
    remainder = residualize(separate, qc)
    u, singular, _ = np.linalg.svd(remainder, full_matrices=False)
    assert singular[1] > 1e-6 and singular[2] < 1e-8
    return x, common, qc, u[:, :2]


def main():
    ts, digest = masks()
    unsorted_t = np.concatenate(ts)
    unsorted_site = np.repeat([0, 1], list(map(len, ts)))
    order = np.argsort(unsorted_t, kind='stable')
    t, site = unsorted_t[order], unsorted_site[order]
    union = np.unique(t)
    threshold = float(chi2.ppf(.95, 2))
    result = {}
    x, common, _, _ = bases(t, site, 3000.)
    direction = np.array([.8, .6])
    amplitude = 5*direction/np.linalg.norm(common @ direction)
    signal = x @ amplitude
    # Same physical amplitude, not equal SNR, for the single-site contamination control.
    signals = {'null': np.zeros(len(t)), 'common': signal, 'NPL_only': signal*(site == 0)}
    for model_tau in [3000., 1000.]:
        _, _, qc, qextra = bases(t, site, model_tau)
        model_result = {}
        for seed in [20260926, 20260927]:
            rng = np.random.default_rng(seed)
            shared = ou(union, rng, 1024)
            noise = np.vstack([(shared[np.searchsorted(union, s)] + ou(s, rng, 1024))/np.sqrt(2.)
                               for s in ts])[order]
            wn = whiten(t, site, noise, model_tau)
            checks = {}
            for name, injection in signals.items():
                wi = whiten(t, site, injection[:, None], model_tau)
                detection = np.sum((qc.T @ wn + qc.T @ wi)**2, axis=0) > threshold
                incompatible = np.sum((qextra.T @ wn + qextra.T @ wi)**2, axis=0) > threshold
                checks[name] = {
                    'detection': interval(int(detection.sum()), 1024),
                    'incompatibility': interval(int(incompatible.sum()), 1024),
                    'detection_and_not_incompatible': interval(int((detection & ~incompatible).sum()), 1024),
                }
            model_result[str(seed)] = checks
        result[str(model_tau)] = model_result
    payload = {
        'scope': 'Synthetic known-covariance GLS, fixed frequency, thinned timestamps; no real amplitudes',
        'frequency_hz': 1e-4, 'true_OU_tau_seconds': 3000, 'cross_site_correlation': .5,
        'common_injection_matched_SNR': 5, 'alpha_arbitrary_units': amplitude.tolist(),
        'analytic_threshold_chi2_df2_95': threshold,
        'results_by_assumed_tau': result, 'archive_sha256': digest,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'dependency_sha256': hashlib.sha256((ROOT/'scripts/clock_mask_injections.py').read_bytes()).hexdigest(),
    }
    out = ROOT/'data/derived/clock-gls-controls-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(payload, indent=2)+'\n')
    for tau, runs in result.items():
        for seed, cases in runs.items():
            print(tau, seed, {case: {metric: v['count'] for metric, v in values.items()}
                              for case, values in cases.items()})


if __name__ == '__main__':
    main()
