"""Synthetic cross-site prediction; local fits prevent train/test leakage."""
import hashlib
import json
from pathlib import Path

import numpy as np

from clock_mask_injections import masks, ROOT
from clock_gls_controls import interval


def precision_apply(t, x, tau=3000.):
    rho = np.exp(-np.diff(t)/tau)
    var = -np.expm1(-2*np.diff(t)/tau)
    innovation = x[1:] - rho[:, None]*x[:-1]
    out = np.zeros_like(x)
    out[0] = x[0]
    out[1:] += innovation/var[:, None]
    out[:-1] -= rho[:, None]*innovation/var[:, None]
    return out


def local_weights(t, site):
    h = 1/(1+2j*np.pi*1e-4*[30., 100.][site])
    wave = h*np.exp(2j*np.pi*1e-4*t)
    x = np.column_stack([[-6.01, 6.95][site]*wave.real,
                         -[-6.01, 6.95][site]*wave.imag,
                         np.ones(len(t)), (t-t.mean())/np.ptp(t)])
    px = precision_apply(t, x)
    weight = np.linalg.solve(x.T@px, px.T)[:2]
    np.testing.assert_allclose(weight@x, np.eye(4)[:2], atol=1e-11)
    return weight


def predictive_score(draws, covariance, source, target):
    s, t = slice(2*source, 2*source+2), slice(2*target, 2*target+2)
    v0 = covariance[t, t]
    vd = v0+covariance[s, s]-covariance[t, s]-covariance[s, t]
    delta = draws[:, t]-draws[:, s]
    q0 = np.sum(draws[:, t]*(draws[:, t]@np.linalg.inv(v0)), axis=1)
    qd = np.sum(delta*(delta@np.linalg.inv(vd)), axis=1)
    return .5*(q0-qd+np.linalg.slogdet(v0)[1]-np.linalg.slogdet(vd)[1])


def main():
    times, archive_hash = masks()
    # Midpoint of common elapsed coverage, selected solely from timestamps.
    midpoint = (max(t[0] for t in times)+min(t[-1] for t in times))/2
    groups = [t[t < midpoint] if half == 0 else t[t >= midpoint]
              for t in times for half in [0, 1]]
    t = np.concatenate(groups)
    site = np.repeat([0, 0, 1, 1], list(map(len, groups)))
    weights = np.zeros((8, len(t)))
    start = 0
    for g, tg in enumerate(groups):
        weights[2*g:2*g+2, start:start+len(tg)] = local_weights(tg, g//2)
        start += len(tg)
    # Exact covariance contraction, bounded memory; retain all cross-group terms.
    covariance = np.zeros((8, 8))
    for first in range(0, len(t), 256):
        sl = slice(first, min(first+256, len(t)))
        block = np.exp(-abs(t[sl, None]-t[None, :])/3000.)
        block *= np.where(site[sl, None] == site[None, :], 1., .5)
        covariance += weights[:, sl]@block@weights.T
    covariance = (covariance+covariance.T)/2
    factor = np.linalg.cholesky(covariance)
    results = []
    # Positive predictive preference in BOTH directions is diagnostic, not a 5% test.
    for seed in [20260928, 20260929]:
        noise = np.random.default_rng(seed).normal(size=(4096, 8))@factor.T
        for phase in [0., np.pi/4, np.pi/2]:
            unit = np.tile([np.cos(phase), np.sin(phase)], 4)
            norm = np.sqrt(unit@np.linalg.solve(covariance, unit))
            for snr in [0., 3., 5., 10.]:
                mean = unit*snr/norm
                cases = {}
                for name, keep in [('common', np.ones(8)),
                                   ('NPL_only', np.array([1]*4+[0]*4)),
                                   ('PTB_only', np.array([0]*4+[1]*4))]:
                    draw = noise+mean*keep
                    forward = predictive_score(draw, covariance, 0, 3)
                    reverse = predictive_score(draw, covariance, 2, 1)
                    cases[name] = interval(int(np.sum((forward > 0)&(reverse > 0))), len(noise))
                results.append({'seed': seed, 'phase_radians': phase,
                                'common_SNR_compressed': snr, 'both_scores_positive': cases})
    result = {
        'scope': 'Known hypothetical Gaussian covariance; compressed local-fit synthetic diagnostic, no measured amplitudes',
        'frequency_hz': 1e-4, 'split_seconds_since_MJD60000': midpoint,
        'groups': ['NPL_early', 'NPL_late', 'PTB_early', 'PTB_late'],
        'group_counts': list(map(len, groups)),
        'coefficient_covariance': covariance.tolist(),
        'threshold': 'both directional predictive log density differences >0; NOT calibrated significance',
        'results': results, 'archive_sha256': archive_hash,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'mask_script_sha256': hashlib.sha256((ROOT/'scripts/clock_mask_injections.py').read_bytes()).hexdigest(),
    }
    out = ROOT/'data/derived/clock-predictive-controls-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print('group counts', result['group_counts'], 'split', midpoint)
    for snr in [0., 3., 5., 10.]:
        selected = [r for r in results if r['common_SNR_compressed'] == snr]
        print(snr, {case: [min(r['both_scores_positive'][case]['fraction'] for r in selected),
                           max(r['both_scores_positive'][case]['fraction'] for r in selected)]
                    for case in ['common', 'NPL_only', 'PTB_only']})


if __name__ == '__main__':
    main()
